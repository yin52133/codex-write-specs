import json
import subprocess
import sys
import tempfile
import textwrap
import unittest
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
SCRIPT_PATH = REPO_ROOT / "scripts" / "validate_writing_tech_specs.py"


def run_validator(*args: str, cwd: Path | None = None) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(SCRIPT_PATH), *args],
        cwd=str(cwd or REPO_ROOT),
        text=True,
        capture_output=True,
    )


class RepoCheckTests(unittest.TestCase):
    def test_repo_check_passes_on_current_repo(self) -> None:
        result = run_validator("repo-check", "--root", str(REPO_ROOT))

        self.assertEqual(result.returncode, 0, msg=result.stdout + result.stderr)
        self.assertNotIn("ERROR", result.stdout)

    def test_repo_check_flags_readme_rule_list_drift(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "skills" / "writing-tech-specs" / "rules").mkdir(parents=True)
            (root / "skills" / "writing-tech-specs" / "SKILL.md").write_text(
                textwrap.dedent(
                    """\
                    ---
                    name: writing-tech-specs
                    description: Use when writing a spec
                    ---

                    - [Output package guidance](rules/output-package.md)
                    - [Review checklist](rules/review-checklist.md)
                    """
                ),
                encoding="utf-8",
            )
            (root / "skills" / "writing-tech-specs" / "rules" / "output-package.md").write_text(
                "# Output Package Guidance\n", encoding="utf-8"
            )
            (root / "skills" / "writing-tech-specs" / "rules" / "review-checklist.md").write_text(
                "# Review Checklist\n", encoding="utf-8"
            )
            (root / "README.md").write_text(
                textwrap.dedent(
                    """\
                    | File | Covers |
                    |------|--------|
                    | `output-package.md` | package shape |
                    """
                ),
                encoding="utf-8",
            )

            result = run_validator("repo-check", "--root", str(root))

            self.assertNotEqual(result.returncode, 0)
            self.assertIn("README", result.stdout)
            self.assertIn("review-checklist.md", result.stdout)


class SpecCheckTests(unittest.TestCase):
    def test_spec_check_flags_missing_required_structure(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            spec = Path(tmp) / "spec.md"
            spec.write_text(
                textwrap.dedent(
                    """\
                    # Example Spec

                    ## Problem and Goal

                    We need a new pipeline.

                    ## Core Decisions

                    1. Use queue.
                    """
                ),
                encoding="utf-8",
            )

            result = run_validator("spec-check", str(spec))

            self.assertNotEqual(result.returncode, 0)
            self.assertIn("missing required section", result.stdout.lower())
            self.assertIn("scope", result.stdout.lower())
            self.assertIn("acceptance", result.stdout.lower())
            self.assertIn("phases", result.stdout.lower())

    def test_spec_check_warns_on_request_parroting_and_missing_concrete_phase_details(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            spec = Path(tmp) / "spec.md"
            spec.write_text(
                textwrap.dedent(
                    """\
                    # Example Spec

                    ## Problem and Goal

                    The user wants a stable reporting pipeline.

                    ## Scope and Non-Goals

                    In scope:
                    - reporting

                    Out of scope:
                    - everything else

                    ## Core Decisions

                    1. **What:** Build a report pipeline.
                       **Why:** Because the user asked for a report pipeline.
                       **Reversal condition:** Another request arrives.

                    ## Failure Cases and Acceptance

                    Capability: reports exist
                      Failure example: report is missing
                      Expected: report exists
                      Completion signal: report file exists

                    ## Implementation Phases or Rollout Steps

                    Phase 1: respond to the request
                    Phase 2: respond to the request
                    Phase 3: respond to the request

                    According to the request, the design should satisfy the request.
                    According to the request, the design should satisfy the request.
                    According to the request, the design should satisfy the request.
                    """
                ),
                encoding="utf-8",
            )

            result = run_validator("spec-check", str(spec))

            self.assertEqual(result.returncode, 0, msg=result.stdout + result.stderr)
            self.assertIn("WARN", result.stdout)
            self.assertIn("request parroting", result.stdout.lower())
            self.assertIn("concrete phase", result.stdout.lower())

    def test_spec_check_errors_on_silent_success_fallback(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            spec = Path(tmp) / "spec.md"
            spec.write_text(
                textwrap.dedent(
                    """\
                    # Example Spec

                    ## Problem and Goal

                    The pipeline must produce deterministic output.

                    ## Scope and Non-Goals

                    In scope:
                    - deterministic output

                    Out of scope:
                    - UI changes

                    ## Data and Interface Contracts

                    If the config file is missing, continue with defaults and return success.

                    ## Failure Cases and Acceptance

                    Capability: deterministic output
                      Failure example: config is missing
                      Expected: deterministic output still happens
                      Completion signal: report exists

                    ## Implementation Phases or Rollout Steps

                    Phase 1: configuration
                      Includes: config loading
                      Done when: config loads
                    """
                ),
                encoding="utf-8",
            )

            result = run_validator("spec-check", str(spec))

            self.assertNotEqual(result.returncode, 0)
            self.assertIn("silently report success", result.stdout.lower())


class PreflightSendTests(unittest.TestCase):
    def test_preflight_send_blocks_secrets_private_paths_and_custom_terms(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            config = root / ".writing-tech-specs-guard.json"
            config.write_text(
                json.dumps(
                    {
                        "blocked_terms": ["AlphaSecretProject"],
                        "blocked_domains": ["internal.example.com"],
                    }
                ),
                encoding="utf-8",
            )

            spec = root / "spec.md"
            spec.write_text(
                textwrap.dedent(
                    """\
                    API key: sk-test-abcdefghijklmnopqrstuvwxyz1234567890
                    Home path: /home/ps/project/private-repo/spec.md
                    Internal host: https://internal.example.com/report
                    Codename: AlphaSecretProject
                    """
                ),
                encoding="utf-8",
            )

            result = run_validator("preflight-send", str(spec), "--config", str(config))

            self.assertNotEqual(result.returncode, 0)
            self.assertIn("secret", result.stdout.lower())
            self.assertIn("private path", result.stdout.lower())
            self.assertIn("blocked domain", result.stdout.lower())
            self.assertIn("blocked term", result.stdout.lower())


if __name__ == "__main__":
    unittest.main()
