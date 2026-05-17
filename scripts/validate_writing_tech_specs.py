#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from dataclasses import dataclass
from pathlib import Path


REPO_REQUIRED_PATHS = [
    Path(".agents/plugins/marketplace.json"),
    Path(".codex-plugin/plugin.json"),
    Path("INSTALL.md"),
    Path("README.md"),
    Path("plugins/codex-write-specs/commands/codex-write-specs.md"),
    Path("plugins/codex-write-specs/commands/writing-tech-specs.md"),
    Path("skills/writing-tech-specs/SKILL.md"),
    Path("skills/writing-tech-specs/rules"),
]

REQUIRED_SECTION_PATTERNS = {
    "problem": [r"problem and goal", r"问题与目标", r"问题和目标"],
    "scope": [r"scope and non-goals", r"\bscope\b", r"范围"],
    "decisions": [r"core decisions", r"核心决策", r"设计原则"],
    "acceptance": [r"failure cases and acceptance", r"\bacceptance\b", r"验收", r"验证"],
    "phases": [r"implementation phases", r"rollout steps", r"实施阶段", r"阶段"],
}

CHECKLIST_REQUIRED_ITEM_FIELDS = [
    "id",
    "title",
    "status",
    "spec_anchor",
    "done_when",
]

VAGUE_ACCEPTANCE_PHRASES = [
    "works correctly",
    "fast enough",
    "should be stable",
    "performs well under load",
]

REQUEST_PARROTING_PHRASES = [
    "according to the request",
    "per the request",
    "the user wants",
    "the user asked",
    "根据需求",
    "按照需求",
    "用户希望",
    "用户要求",
]

PHASE_DETAIL_MARKERS = [
    "done when",
    "verify:",
    "goal:",
    "includes:",
    "blocks:",
    "验证",
    "目标",
    "完成信号",
    "完成时",
    "依赖",
    "包括",
]

DECISION_MARKERS = [
    "what:",
    "why:",
    "reversal condition",
    "取舍",
    "原因",
]

SILENT_SUCCESS_PATTERNS = [
    re.compile(r"continue with defaults and return success", re.IGNORECASE),
    re.compile(r"skip .* and finish normally", re.IGNORECASE),
    re.compile(r"missing .* continue .* success", re.IGNORECASE),
    re.compile(r"缺.*继续.*成功"),
    re.compile(r"跳过.*成功"),
]

FALLBACK_TERMS = [
    "fallback",
    "best effort",
    "partial success",
    "graceful degradation",
    "degradation",
    "continue on error",
    "retry",
    "skip",
]

FALLBACK_DETAIL_TERMS = [
    "trigger",
    "status",
    "visibility",
    "invariant",
    "触发",
    "状态",
    "可见",
    "不变量",
]

SECRET_PATTERNS = [
    ("secret", re.compile(r"\bsk-[A-Za-z0-9]{20,}\b")),
    ("secret", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("secret", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("secret", re.compile(r"https://hooks\.slack\.com/services/[A-Za-z0-9/_-]+")),
]

PRIVATE_PATH_PATTERNS = [
    re.compile(r"/home/[^/\s]+/[^\s]+"),
    re.compile(r"/Users/[^/\s]+/[^\s]+"),
    re.compile(r"[A-Za-z]:\\Users\\[^\\\s]+\\[^\s]+"),
]


@dataclass
class Issue:
    level: str
    path: Path
    message: str


def add_issue(issues: list[Issue], level: str, path: Path, message: str) -> None:
    issues.append(Issue(level=level, path=path, message=message))


def normalize_heading(text: str) -> str:
    text = text.strip().lower()
    text = re.sub(r"^\d+(\.\d+)*\s*", "", text)
    return text


def normalize_line(text: str) -> str:
    lowered = text.strip().lower()
    lowered = re.sub(r"[`*_>#-]", " ", lowered)
    lowered = re.sub(r"\s+", " ", lowered)
    lowered = re.sub(r"[^\w\u4e00-\u9fff ]", "", lowered)
    return lowered.strip()


def extract_headings(text: str) -> list[str]:
    markdown_headings = [
        normalize_heading(match.group(1))
        for match in re.finditer(r"^#{1,6}\s+(.*)$", text, re.MULTILINE)
    ]
    html_headings = [
        normalize_heading(re.sub(r"<[^>]+>", " ", match.group(2)))
        for match in re.finditer(r"<h([1-6])(?:\s[^>]*)?>(.*?)</h\1>", text, re.IGNORECASE | re.DOTALL)
    ]
    return markdown_headings + html_headings


def heading_exists(headings: list[str], patterns: list[str]) -> bool:
    for heading in headings:
        for pattern in patterns:
            if re.search(pattern, heading):
                return True
    return False


def extract_section(text: str, title_patterns: list[str]) -> str:
    if re.search(r"<h[1-6](?:\s[^>]*)?>", text, re.IGNORECASE):
        return extract_html_section(text, title_patterns)

    lines = text.splitlines()
    start = None
    start_level = None
    for index, line in enumerate(lines):
        match = re.match(r"^(#{1,6})\s+(.*)$", line)
        if not match:
            continue
        heading = normalize_heading(match.group(2))
        if any(re.search(pattern, heading) for pattern in title_patterns):
            start = index + 1
            start_level = len(match.group(1))
            break
    if start is None:
        return ""
    end = len(lines)
    for index in range(start, len(lines)):
        match = re.match(r"^(#{1,6})\s+(.*)$", lines[index])
        if match and len(match.group(1)) <= (start_level or 0):
            end = index
            break
    return "\n".join(lines[start:end]).strip()


def extract_html_section(text: str, title_patterns: list[str]) -> str:
    heading_pattern = re.compile(r"<h([1-6])(?:\s[^>]*)?>(.*?)</h\1>", re.IGNORECASE | re.DOTALL)
    headings = list(heading_pattern.finditer(text))
    for index, match in enumerate(headings):
        heading = normalize_heading(re.sub(r"<[^>]+>", " ", match.group(2)))
        if not any(re.search(pattern, heading) for pattern in title_patterns):
            continue
        level = int(match.group(1))
        start = match.end()
        end = len(text)
        for next_match in headings[index + 1 :]:
            if int(next_match.group(1)) <= level:
                end = next_match.start()
                break
        return text[start:end].strip()
    return ""


def markdown_links(text: str) -> list[str]:
    return [match.group(1).strip() for match in re.finditer(r"\[[^\]]+\]\(([^)]+)\)", text)]


def is_local_link(target: str) -> bool:
    target = target.strip("<>")
    return not (
        target.startswith("#")
        or "://" in target
        or target.startswith("mailto:")
    )


def link_target(base: Path, target: str) -> Path:
    cleaned = target.strip("<>").split("#", 1)[0].split("?", 1)[0]
    return (base / cleaned).resolve()


def load_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def discover_guard_config(target: Path) -> Path | None:
    for parent in [target.parent, *target.parents]:
        candidate = parent / ".writing-tech-specs-guard.json"
        if candidate.exists():
            return candidate
    return None


def load_guard_config(config_path: Path | None) -> dict[str, list[str]]:
    if config_path is None or not config_path.exists():
        return {}
    with config_path.open("r", encoding="utf-8") as handle:
        data = json.load(handle)
    if not isinstance(data, dict):
        raise ValueError("guard config must be a JSON object")
    normalized: dict[str, list[str]] = {}
    for key, value in data.items():
        if isinstance(value, list):
            normalized[key] = [str(item) for item in value]
    return normalized


def validate_links(path: Path, issues: list[Issue]) -> None:
    text = load_text(path)
    for target in markdown_links(text):
        if not is_local_link(target):
            continue
        resolved = link_target(path.parent, target)
        if not resolved.exists():
            add_issue(issues, "ERROR", path, f"broken local link: {target}")


def repo_check(root: Path) -> list[Issue]:
    issues: list[Issue] = []
    for relpath in REPO_REQUIRED_PATHS:
        if not (root / relpath).exists():
            add_issue(issues, "ERROR", root / relpath, "required repository path is missing")

    skill_path = root / "skills" / "writing-tech-specs" / "SKILL.md"
    rules_dir = root / "skills" / "writing-tech-specs" / "rules"
    readme_path = root / "README.md"
    plugin_path = root / ".codex-plugin" / "plugin.json"
    marketplace_path = root / ".agents" / "plugins" / "marketplace.json"
    if (
        not skill_path.exists()
        or not rules_dir.exists()
        or not readme_path.exists()
        or not plugin_path.exists()
        or not marketplace_path.exists()
    ):
        return issues

    try:
        plugin = json.loads(load_text(plugin_path))
    except json.JSONDecodeError as exc:
        add_issue(issues, "ERROR", plugin_path, f"plugin manifest is not valid JSON: {exc}")
        plugin = {}

    if isinstance(plugin, dict):
        if plugin.get("name") != "codex-write-specs":
            add_issue(issues, "ERROR", plugin_path, "plugin manifest name must be codex-write-specs")
        if plugin.get("skills") != "./skills/":
            add_issue(issues, "ERROR", plugin_path, "plugin manifest must point skills to ./skills/")
        if plugin.get("commands") != "./commands/":
            add_issue(issues, "ERROR", plugin_path, "plugin manifest must point commands to ./commands/")
        interface = plugin.get("interface")
        capabilities = interface.get("capabilities") if isinstance(interface, dict) else None
        if not isinstance(capabilities, list) or "Interactive" not in capabilities:
            add_issue(issues, "ERROR", plugin_path, "plugin manifest must include Interactive capability for slash commands")
    else:
        add_issue(issues, "ERROR", plugin_path, "plugin manifest must be a JSON object")

    try:
        marketplace = json.loads(load_text(marketplace_path))
    except json.JSONDecodeError as exc:
        add_issue(issues, "ERROR", marketplace_path, f"marketplace manifest is not valid JSON: {exc}")
        marketplace = {}

    if isinstance(marketplace, dict):
        entries = marketplace.get("plugins")
        if not isinstance(entries, list) or not entries:
            add_issue(issues, "ERROR", marketplace_path, "marketplace manifest must contain at least one plugin entry")
        if marketplace.get("name") != "yin52133-codex-write-specs":
            add_issue(issues, "ERROR", marketplace_path, "marketplace manifest name must be yin52133-codex-write-specs")
        elif not any(
            isinstance(entry, dict)
            and entry.get("name") == "codex-write-specs"
            and isinstance(entry.get("source"), dict)
            and entry["source"].get("path") == "./plugins/codex-write-specs"
            for entry in entries
        ):
            add_issue(issues, "ERROR", marketplace_path, "marketplace must expose codex-write-specs from ./plugins/codex-write-specs")
    else:
        add_issue(issues, "ERROR", marketplace_path, "marketplace manifest must be a JSON object")

    actual_rules = sorted(path.name for path in rules_dir.glob("*.md"))
    skill_text = load_text(skill_path)
    readme_text = load_text(readme_path)

    skill_rules = sorted(set(re.findall(r"\]\(rules/([^)]+\.md)\)", skill_text)))
    readme_rules = sorted(set(re.findall(r"\|\s*`([^`]+\.md)`\s*\|", readme_text)))

    missing_from_skill = sorted(set(actual_rules) - set(skill_rules))
    missing_from_readme = sorted(set(actual_rules) - set(readme_rules))
    extra_in_skill = sorted(set(skill_rules) - set(actual_rules))
    extra_in_readme = sorted(set(readme_rules) - set(actual_rules))

    for name in missing_from_skill:
        add_issue(issues, "ERROR", skill_path, f"SKILL.md rules list is missing {name}")
    for name in missing_from_readme:
        add_issue(issues, "ERROR", readme_path, f"README.md rules list is missing {name}")
    for name in extra_in_skill:
        add_issue(issues, "ERROR", skill_path, f"SKILL.md references missing rule file {name}")
    for name in extra_in_readme:
        add_issue(issues, "ERROR", readme_path, f"README.md references missing rule file {name}")

    validate_links(skill_path, issues)
    validate_links(readme_path, issues)
    for rule in rules_dir.glob("*.md"):
        validate_links(rule, issues)

    return issues


def check_required_sections(path: Path, text: str, issues: list[Issue]) -> None:
    headings = extract_headings(text)
    for name, patterns in REQUIRED_SECTION_PATTERNS.items():
        if not heading_exists(headings, patterns):
            add_issue(issues, "ERROR", path, f"missing required section: {name}")


def check_vague_acceptance(path: Path, text: str, issues: list[Issue]) -> None:
    lowered = text.lower()
    for phrase in VAGUE_ACCEPTANCE_PHRASES:
        if phrase in lowered:
            add_issue(issues, "ERROR", path, f"vague acceptance phrase found: {phrase}")


def check_request_parroting(path: Path, text: str, issues: list[Issue]) -> None:
    lowered = text.lower()
    phrase_hits = sum(lowered.count(phrase) for phrase in REQUEST_PARROTING_PHRASES if phrase.isascii())
    phrase_hits += sum(text.count(phrase) for phrase in REQUEST_PARROTING_PHRASES if not phrase.isascii())

    normalized_lines = []
    for raw in text.splitlines():
        stripped = raw.strip()
        if not stripped or stripped.startswith("#") or stripped.startswith("```"):
            continue
        normalized = normalize_line(stripped)
        if len(normalized) >= 20:
            normalized_lines.append(normalized)
    repeated = [line for line, count in Counter(normalized_lines).items() if count >= 2]

    if phrase_hits >= 2 or any(any(term in line for term in ("request", "需求", "用户")) for line in repeated):
        add_issue(issues, "WARN", path, "request parroting smell: repeated lines or repeated references to the request instead of design decisions")


def check_decision_and_phase_specificity(path: Path, text: str, issues: list[Issue]) -> None:
    decisions = extract_section(text, REQUIRED_SECTION_PATTERNS["decisions"])
    if decisions:
        lowered = decisions.lower()
        if not any(marker in lowered for marker in DECISION_MARKERS):
            add_issue(issues, "WARN", path, "core decisions section lacks explicit design-principle markers such as What/Why/Reversal condition")

    phases = extract_section(text, REQUIRED_SECTION_PATTERNS["phases"])
    if phases:
        phase_markers = len(re.findall(r"^\s*(phase\s+\d+|阶段\s*\d+)", phases, re.IGNORECASE | re.MULTILINE))
        if phase_markers == 0:
            phase_markers = len(re.findall(r"^\s*(\d+\.)", phases, re.MULTILINE))
        lowered = phases.lower()
        if phase_markers >= 2 and not any(marker in lowered for marker in PHASE_DETAIL_MARKERS):
            add_issue(issues, "WARN", path, "concrete phase smell: implementation phases exist but lack concrete phase details or completion signals")


def check_fallback_semantics(path: Path, text: str, issues: list[Issue]) -> None:
    for pattern in SILENT_SUCCESS_PATTERNS:
        if pattern.search(text):
            add_issue(issues, "ERROR", path, "invalid input or missing dependencies appear to silently report success or quietly skip required work")
            break

    lowered = text.lower()
    if any(term in lowered for term in FALLBACK_TERMS):
        if not any(term in lowered for term in FALLBACK_DETAIL_TERMS):
            add_issue(issues, "WARN", path, "fallback semantics smell: retry/degradation/skip/partial-success behavior appears without explicit trigger, status, visibility, and invariant rules")


def check_html_structure(path: Path, text: str, issues: list[Issue]) -> None:
    if path.suffix.lower() not in {".html", ".htm"}:
        return
    if not re.search(r"<title>\s*[^<]+?\s*</title>", text, re.IGNORECASE | re.DOTALL):
        add_issue(issues, "ERROR", path, "HTML spec is missing a meaningful title element")
    if not re.search(r"<h1(?:\s[^>]*)?>\s*.+?\s*</h1>", text, re.IGNORECASE | re.DOTALL):
        add_issue(issues, "ERROR", path, "HTML spec is missing an h1 heading")

    section_headings = re.findall(r"<h([2-6])([^>]*)>", text, re.IGNORECASE)
    for level, attrs in section_headings:
        if "id=" not in attrs.lower():
            add_issue(issues, "WARN", path, f"HTML h{level} heading lacks a stable id anchor")
            break

    if path.name.lower() == "index.html" and not re.search(r'href=["\']modules/[^"\']+\.html(?:#[^"\']*)?["\']', text, re.IGNORECASE):
        add_issue(issues, "ERROR", path, "index.html must link to at least one modules/*.html submodule page")


def check_html_mermaid_runtime(path: Path, text: str, issues: list[Issue]) -> None:
    if path.suffix.lower() not in {".html", ".htm"}:
        return
    has_mermaid_block = bool(
        re.search(r'class=["\'][^"\']*\bmermaid\b', text, re.IGNORECASE)
        or re.search(r"<pre[^>]*>\s*(flowchart|sequenceDiagram|stateDiagram-v2|classDiagram|erDiagram|gantt|journey|mindmap|graph)\b", text, re.IGNORECASE)
    )
    if not has_mermaid_block:
        return
    if "mermaid.initialize" not in text:
        add_issue(issues, "ERROR", path, "HTML contains Mermaid diagrams but does not configure mermaid.initialize")
    if "mermaid" in text and "<script" not in text.lower():
        add_issue(issues, "ERROR", path, "HTML contains Mermaid diagrams but does not load a Mermaid script")


def spec_check(path: Path) -> list[Issue]:
    issues: list[Issue] = []
    text = load_text(path)
    check_required_sections(path, text, issues)
    check_vague_acceptance(path, text, issues)
    check_request_parroting(path, text, issues)
    check_decision_and_phase_specificity(path, text, issues)
    check_fallback_semantics(path, text, issues)
    check_html_structure(path, text, issues)
    check_html_mermaid_runtime(path, text, issues)
    return issues


def checklist_check(path: Path) -> list[Issue]:
    issues: list[Issue] = []
    if path.suffix.lower() != ".json":
        add_issue(issues, "ERROR", path, "checklist must be a JSON file")
        return issues

    try:
        data = json.loads(load_text(path))
    except json.JSONDecodeError as exc:
        add_issue(issues, "ERROR", path, f"checklist is not valid JSON: {exc}")
        return issues

    if not isinstance(data, dict):
        add_issue(issues, "ERROR", path, "checklist must be a JSON object")
        return issues

    items = data.get("items")
    if not isinstance(items, list):
        add_issue(issues, "ERROR", path, "checklist must contain an items array")
        return issues

    for index, item in enumerate(items):
        if not isinstance(item, dict):
            add_issue(issues, "ERROR", path, f"checklist item {index} must be an object")
            continue
        for field in CHECKLIST_REQUIRED_ITEM_FIELDS:
            if field not in item or item[field] in ("", None):
                add_issue(issues, "ERROR", path, f"checklist item {index} missing required field: {field}")
        if item.get("status") not in {"pending", "in_progress", "done", "blocked", "cancelled"}:
            add_issue(issues, "WARN", path, f"checklist item {index} uses a non-standard status")

    return issues


def preflight_send(path: Path, config_path: Path | None) -> list[Issue]:
    issues: list[Issue] = []
    text = load_text(path)
    config = load_guard_config(config_path or discover_guard_config(path))

    for label, pattern in SECRET_PATTERNS:
        if pattern.search(text):
            add_issue(issues, "ERROR", path, f"{label} detected by preflight scan")

    for pattern in PRIVATE_PATH_PATTERNS:
        if pattern.search(text):
            add_issue(issues, "ERROR", path, "private path detected by preflight scan")
            break

    for domain in config.get("blocked_domains", []):
        if domain and domain in text:
            add_issue(issues, "ERROR", path, f"blocked domain detected by preflight scan: {domain}")

    for term in config.get("blocked_terms", []):
        if term and term in text:
            add_issue(issues, "ERROR", path, f"blocked term detected by preflight scan: {term}")

    for prefix in config.get("blocked_path_prefixes", []):
        if prefix and prefix in text:
            add_issue(issues, "ERROR", path, f"blocked path prefix detected by preflight scan: {prefix}")

    for repo_name in config.get("blocked_repo_names", []):
        if repo_name and repo_name in text:
            add_issue(issues, "ERROR", path, f"blocked repo name detected by preflight scan: {repo_name}")

    return issues


def print_issues(issues: list[Issue]) -> None:
    for issue in issues:
        print(f"{issue.level} {issue.path}: {issue.message}")
    errors = sum(issue.level == "ERROR" for issue in issues)
    warnings = sum(issue.level == "WARN" for issue in issues)
    print(f"SUMMARY errors={errors} warnings={warnings}")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Validate writing-tech-specs repository content and generated specs.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    repo_parser = subparsers.add_parser("repo-check", help="Validate the skill repository itself.")
    repo_parser.add_argument("--root", type=Path, default=Path.cwd())

    spec_parser = subparsers.add_parser("spec-check", help="Validate a generated or edited spec file.")
    spec_parser.add_argument("path", type=Path)

    checklist_parser = subparsers.add_parser("checklist-check", help="Validate a JSON execution checklist.")
    checklist_parser.add_argument("path", type=Path)

    send_parser = subparsers.add_parser("preflight-send", help="Scan a file for secrets, privacy leaks, and blocked terms before sending it to an API.")
    send_parser.add_argument("path", type=Path)
    send_parser.add_argument("--config", type=Path, default=None)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "repo-check":
        issues = repo_check(args.root.resolve())
    elif args.command == "spec-check":
        issues = spec_check(args.path.resolve())
    elif args.command == "checklist-check":
        issues = checklist_check(args.path.resolve())
    elif args.command == "preflight-send":
        issues = preflight_send(args.path.resolve(), args.config.resolve() if args.config else None)
    else:
        parser.error(f"unknown command: {args.command}")
        return 2

    print_issues(issues)
    return 1 if any(issue.level == "ERROR" for issue in issues) else 0


if __name__ == "__main__":
    raise SystemExit(main())
