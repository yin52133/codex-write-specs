

<a id="english"></a>

# codex-write-specs

Language: [English](#english) | [中文](#chinese)

A Codex plugin for writing HTML-first technical specs and plans that an engineer or the next agent can implement without guessing.

Quick install:

```bash
codex plugin marketplace add yin52133/codex-write-specs --ref main
```

Full install and troubleshooting guide: [INSTALL.md](INSTALL.md).

## What this skill emphasizes

- direct problem statements instead of background-heavy openings
- truthfulness over user-pleasing prose; if a requirement is broken, unsafe, or underspecified, say so directly
- explicit failure semantics; do not invent silent success, silent skip, or best-effort fallback unless the design actually requires it
- explicit boundaries, ownership, call order, and failure branches
- goal-driven implementation phases with explicit verification signals
- HTML-first design docs by default, with Markdown kept as a legacy fallback when the repo or reviewer requires it
- indexed `index.html` entry docs plus submodule HTML pages for detailed design
- Mermaid-backed UML diagrams for boundaries, flows, state machines, schemas, classes, rollout timelines, and other visual design needs
- boundary/architecture diagrams when the boundary is new, changed, ambiguous, or materially important, and reuse/update existing canonical diagrams instead of redrawing them in every iteration
- checkable contracts and observable acceptance criteria
- JSON execution checklists when tracking is part of the deliverable
- filesystem layout contracts with a stable root plus a tree or prefix layout, including outputs outside the repo such as mounted paths or S3 prefixes
- incremental revision of existing canonical docs instead of blind rewrites
- one strongest version of each point; no filler or paraphrase loops
- guidance first: adapt to the current repo's conventions instead of forcing a local file pattern
- direct language; avoid `不是X，而是Y` / `not X, but Y` rhetoric

## Included guidance

`.codex-plugin/plugin.json` is the plugin manifest. `SKILL.md` is the skill entry point.

The `rules/` directory covers:

| File | Covers |
|------|--------|
| `output-package.md` | how to choose doc/package shape without forcing local conventions |
| `html-output-rules.md` | HTML-first package rules, Mermaid rendering setup, and JSON checklist format |
| `required-sections.md` | default section set for a buildable main spec |
| `diagram-rules.md` | when to draw diagrams, when to reuse existing canonical diagrams, and how detailed they should be |
| `mermaid-uml-rules.md` | which Mermaid UML diagram type to use for each design scenario |
| `filesystem-layout-rules.md` | how to document repo-local or external output layouts with a stable root and ownership rules |
| `contract-rules.md` | interface, schema, state machine, storage semantics, and explicit failure behavior |
| `acceptance-rules.md` | checkable completion criteria and zero-tolerance wording |
| `goal-driven-development-rules.md` | assumptions, simplicity boundaries, surgical changes, and phase verification loops |
| `style-rules.md` | direct prose, anti-repetition rules, wording constraints, and truthfulness rules |
| `review-checklist.md` | final handoff gate |

## Process design

This skill treats spec work as build design, not narration.

- implementation plans can use the full spec structure
- every implementation phase should state its goal, scoped changes, verification check, and blocking dependency
- new design packages default to `design/index.html` plus detailed `design/modules/*.html` pages
- Mermaid diagrams must render directly in HTML through a configured Mermaid runtime
- execution checklists stay in structured JSON, normally `design/checklist.json`
- workflow, migration, rollout, and cutover plans keep the same rigor, but only include sections that materially apply
- when a repository already has canonical docs, update them in place instead of cloning the same content into a parallel plan
- diagrams are conditional; draw them when order, branching, ownership, or boundaries would otherwise be ambiguous
- incremental updates must propagate downstream references in the same pass
- if a spec revision creates or changes pending implementation work in a canonically tracked area, sync the corresponding tracker item and point it to the affected spec section
- if the spec is only catching up to already-shipped behavior, do not create checklist churn just to mirror the prose

## Install in Codex

Use the Codex plugin marketplace command. Do not clone the repository into `~/plugins` or edit marketplace JSON by hand.

Install from GitHub:

```bash
codex plugin marketplace add yin52133/codex-write-specs --ref main
```

Use another branch, tag, or commit only when needed:

```bash
codex plugin marketplace add yin52133/codex-write-specs --ref <branch-or-tag-or-commit>
```

Equivalent full URL form:

```bash
codex plugin marketplace add https://github.com/yin52133/codex-write-specs
```

For local development of this repository:

```bash
codex plugin marketplace add /home/ps/project/codex-write-specs
```

This repository includes `.agents/plugins/marketplace.json`, which exposes the plugin package at `plugins/codex-write-specs/`. The marketplace name is `yin52133-codex-write-specs`; the plugin name is `codex-write-specs`.

See [INSTALL.md](INSTALL.md) for upgrade, remove, local development install, and verification commands.

Legacy skill-only install is a fallback for old Codex versions without `codex plugin marketplace`:

```text
Install the `writing-tech-specs` skill from `https://github.com/yin52133/codex-write-specs`.

Requirements:
- use `install-skill-from-github.py` from PATH, not an absolute system path
- install the skill under `skills/writing-tech-specs/`
- verify that `SKILL.md` and the `rules/` files exist after install
- then show me two example invocations: one for an implementation plan and one for a migration plan
```

## Usage examples

Explicit skill invocation:

```text
$codex-write-specs:writing-tech-specs write an HTML implementation spec for a retry-safe job processor
$codex-write-specs:writing-tech-specs update the existing storage spec for the new ownership model
```

Slash command entry points:

```text
/writing-tech-specs write an HTML implementation spec for a retry-safe job processor
/writing-tech-specs write an HTML RFC for a lease-based retry handoff with Mermaid diagrams
/writing-tech-specs write a migration plan from polling to event-driven processing with checklist.json
/writing-tech-specs write a rollout plan for a schema change with canary checks
/writing-tech-specs write a cutover plan for moving report outputs from local disk to S3
/writing-tech-specs update the existing storage spec for the new ownership model
/codex-write-specs write an HTML architecture spec for a new ownership boundary
```

## Repository layout

The repo is intentionally small:

```text
.
├── .agents/
│   └── plugins/
│       └── marketplace.json
├── .codex-plugin/
│   └── plugin.json -> plugins/codex-write-specs/.codex-plugin/plugin.json
├── INSTALL.md
├── README.md
├── LICENSE
├── scripts/
│   └── validate_writing_tech_specs.py
├── skills -> plugins/codex-write-specs/skills
├── plugins/
│   └── codex-write-specs/
│       ├── commands/
│       │   ├── codex-write-specs.md
│       │   └── writing-tech-specs.md
│       ├── .codex-plugin/
│       │   └── plugin.json
│       └── skills/
│           └── writing-tech-specs/
│               ├── SKILL.md
│               └── rules/
│                   ├── output-package.md
│                   ├── html-output-rules.md
│                   ├── required-sections.md
│                   ├── diagram-rules.md
│                   ├── mermaid-uml-rules.md
│                   ├── filesystem-layout-rules.md
│                   ├── contract-rules.md
│                   ├── acceptance-rules.md
│                   ├── goal-driven-development-rules.md
│                   ├── style-rules.md
│                   └── review-checklist.md
└── tests/
    └── test_validate_writing_tech_specs.py
```

- `.agents/plugins/marketplace.json` lets `codex plugin marketplace add ...` install `plugins/codex-write-specs/` through the standard marketplace command
- `plugins/codex-write-specs/.codex-plugin/plugin.json` declares the plugin package, `Interactive` capability, skill path, and command path
- `plugins/codex-write-specs/commands/writing-tech-specs.md` provides the primary `/writing-tech-specs` slash command
- `plugins/codex-write-specs/commands/codex-write-specs.md` provides the `/codex-write-specs` plugin-name alias
- `plugins/codex-write-specs/skills/writing-tech-specs/SKILL.md` is the skill entry point and routing surface, invoked explicitly as `$codex-write-specs:writing-tech-specs`
- `plugins/codex-write-specs/skills/writing-tech-specs/rules/` holds the detailed writing and handoff rules
- root `.codex-plugin` and `skills` are compatibility symlinks for legacy paths
- `scripts/validate_writing_tech_specs.py` validates the repo, candidate specs, and pre-send leakage checks
- `tests/test_validate_writing_tech_specs.py` covers the validator behavior

## Local validation

This repo includes a local validator at `scripts/validate_writing_tech_specs.py`.

Use it in four modes:

```bash
python3 scripts/validate_writing_tech_specs.py repo-check
python3 scripts/validate_writing_tech_specs.py spec-check /path/to/design/index.html
python3 scripts/validate_writing_tech_specs.py checklist-check /path/to/design/checklist.json
python3 scripts/validate_writing_tech_specs.py preflight-send /path/to/design/index.html
```

What each mode checks:

- `repo-check`: repository self-check for plugin manifest, `README.md`, `SKILL.md`, `rules/`, local links, and rule-list drift
- `spec-check`: required structure for Markdown or HTML plus high-confidence bad smells such as request parroting, missing concrete phase details, vague acceptance language, and silent-success fallback semantics
- `checklist-check`: validates that execution tracking is JSON and each item has required spec linkage and completion fields
- `preflight-send`: privacy and leakage gate before sending a spec to any API; blocks obvious secrets, private absolute paths, and custom blocked terms/domains/path prefixes/repo names

Optional preflight config:

Create `.writing-tech-specs-guard.json` near the spec or pass `--config` explicitly.

```json
{
  "blocked_terms": ["AlphaSecretProject"],
  "blocked_domains": ["internal.example.com"],
  "blocked_path_prefixes": ["/mnt/private/"],
  "blocked_repo_names": ["private-strategy-repo"]
}
```

Exit behavior:

- `ERROR` findings return non-zero and should block CI or API handoff
- `WARN` findings are smell-level review prompts and do not fail by themselves

---

<a id="chinese"></a>

# codex-write-specs（中文说明）

语言切换：[English](#english) | [中文](#chinese)

这是一个用于编写技术方案、实施计划、迁移计划和架构说明的 Codex plugin，目标是让工程师或下一个 agent 不靠猜也能直接开工。

快速安装：

```bash
codex plugin marketplace add yin52133/codex-write-specs --ref main
```

完整安装和排查指南：[INSTALL.md](INSTALL.md)。

## 这个 skill 强调什么

- 先直接写问题，不先铺背景
- 实事求是，不为了讨好使用者把有问题的需求写得像没问题一样
- 错误语义要明确；不要默认加静默成功、静默跳过、best-effort 兜底，除非设计真的要求这样做
- 实施阶段要面向目标，并写清楚可验证信号
- 新设计文档默认输出 HTML；Markdown 只作为已有 Markdown 规范、显式要求或渲染环境受限时的 legacy fallback
- 默认用带索引的 `index.html` 加子模块 HTML 页面承载详细设计
- 用 Mermaid 绘制 UML 和流程图，并在 HTML 中配置运行时，让图可以直接渲染
- 执行 checklist 继续用 JSON
- 边界、所有权、调用顺序、失败分支都要写清楚
- 架构/边界图只在边界是新的、变了、不清楚、或者对实现真的重要时才要求；已有 canonical 图应复用或原位更新，不要每轮重画
- 契约和验收标准必须可检查
- 文件结构契约要先声明稳定根路径，再写 tree 或 prefix layout；仓库外输出路径也要能表达清楚
- 修改旧文档时默认做增量修订，不做整套重写
- 每个点只保留一个最强表达，不写车轱辘话
- 以指导为主：优先适配当前仓库已有约定，不强推本地文件命名模板
- 语言直接，避免 `不是X，而是Y` 这种反转句式

## 包含的规则文件

`.codex-plugin/plugin.json` 是 plugin manifest。`SKILL.md` 是 skill 入口。

`rules/` 目录分别负责：

| 文件 | 说明 |
|------|------|
| `output-package.md` | 如何选择文档形态，而不是强制某套本地文件结构 |
| `html-output-rules.md` | HTML-first 输出包、Mermaid 渲染配置和 JSON checklist 格式 |
| `required-sections.md` | 一份可施工主文档通常需要哪些章节 |
| `diagram-rules.md` | 什么时候该画图、什么时候应复用已有 canonical 图、图要画到什么精度 |
| `mermaid-uml-rules.md` | Mermaid UML 图形类型及其适用场景 |
| `filesystem-layout-rules.md` | 如何用稳定根路径 + tree/prefix layout + ownership 规则描述目录和输出布局 |
| `contract-rules.md` | 接口、schema、状态机、存储语义，以及失败行为如何写清楚 |
| `acceptance-rules.md` | 如何写可检查的完成信号和零容忍约束 |
| `goal-driven-development-rules.md` | 假设、简化边界、外科手术式变更和阶段验证循环 |
| `style-rules.md` | 直接表达、反重复、禁用措辞，以及“不要讨好式兜底”的写法约束 |
| `review-checklist.md` | 最终交付前的硬检查 |

## 流程设计

这个 skill 把写 spec 当成“可施工设计”，不是“叙述性文档”。

- implementation plan 可以使用完整 spec 结构
- 每个实施阶段都应写目标、变更范围、验证检查和阻塞依赖
- 新设计包默认使用 `design/index.html` 和详细的 `design/modules/*.html`
- HTML 中的 Mermaid 图必须配置运行时并能直接渲染
- 执行 checklist 保持结构化 JSON，通常是 `design/checklist.json`
- workflow、migration、rollout、cutover 也遵守同样的严谨度，但只保留真正适用的章节
- 如果仓库已经有 canonical 文档，就应在原位增量更新，而不是平行再写一份 plan
- 图是条件性的；只有顺序、分支、所有权或边界否则会变得含糊时才画
- 增量修订时，要在同一轮把下游引用一起更新掉
- 如果 spec 修订新增了或改变了某个仍待实现的工作，并且该工作流本来就在 canonical tracker 里追踪，就要同步更新对应 tracker item，并标到具体 spec section
- 如果只是 spec 在追平已经上线的行为，不要为了对齐 prose 强行制造 checklist 噪音

## 在 Codex 里安装

使用 Codex plugin marketplace 标准命令安装。不要手工 clone 到 `~/plugins`，也不要手工覆盖 marketplace JSON。

从 GitHub 安装：

```bash
codex plugin marketplace add yin52133/codex-write-specs --ref main
```

只有需要使用其他分支、tag 或 commit 时才改 `--ref`：

```bash
codex plugin marketplace add yin52133/codex-write-specs --ref <branch-or-tag-or-commit>
```

等价的完整 URL 写法：

```bash
codex plugin marketplace add https://github.com/yin52133/codex-write-specs
```

本地开发当前仓库时：

```bash
codex plugin marketplace add /home/ps/project/codex-write-specs
```

本仓库包含 `.agents/plugins/marketplace.json`，它会通过标准 marketplace 命令暴露 `plugins/codex-write-specs/` 下的 plugin package。marketplace 名是 `yin52133-codex-write-specs`，plugin 名是 `codex-write-specs`。

升级、移除、本地开发安装和验证命令见 [INSTALL.md](INSTALL.md)。

Legacy skill-only 安装只作为旧版 Codex 没有 `codex plugin marketplace` 命令时的备用：

```text
帮我从 `https://github.com/yin52133/codex-write-specs` 安装 `writing-tech-specs` 这个 skill。

要求：
- 用 PATH 里的 `install-skill-from-github.py`，不要写系统绝对路径
- 安装到 `skills/writing-tech-specs/`
- 安装后确认 `SKILL.md` 和 `rules/` 目录里的规则文件都在
- 然后给我两个调用示例：一个 implementation plan，一个 migration plan
```

## 使用示例

显式调用 skill：

```text
$codex-write-specs:writing-tech-specs write an HTML implementation spec for a retry-safe job processor
$codex-write-specs:writing-tech-specs update the existing storage spec for the new ownership model
```

Slash command 入口：

```text
/writing-tech-specs write an HTML implementation spec for a retry-safe job processor
/writing-tech-specs write an HTML RFC for a lease-based retry handoff with Mermaid diagrams
/writing-tech-specs write a migration plan from polling to event-driven processing with checklist.json
/writing-tech-specs write a rollout plan for a schema change with canary checks
/writing-tech-specs write a cutover plan for moving report outputs from local disk to S3
/writing-tech-specs update the existing storage spec for the new ownership model
/codex-write-specs write an HTML architecture spec for a new ownership boundary
```

## 目录结构

这个仓库刻意保持很小：

```text
.
├── .agents/
│   └── plugins/
│       └── marketplace.json
├── .codex-plugin/
│   └── plugin.json -> plugins/codex-write-specs/.codex-plugin/plugin.json
├── INSTALL.md
├── README.md
├── LICENSE
├── scripts/
│   └── validate_writing_tech_specs.py
├── skills -> plugins/codex-write-specs/skills
├── plugins/
│   └── codex-write-specs/
│       ├── commands/
│       │   ├── codex-write-specs.md
│       │   └── writing-tech-specs.md
│       ├── .codex-plugin/
│       │   └── plugin.json
│       └── skills/
│           └── writing-tech-specs/
│               ├── SKILL.md
│               └── rules/
│                   ├── output-package.md
│                   ├── html-output-rules.md
│                   ├── required-sections.md
│                   ├── diagram-rules.md
│                   ├── mermaid-uml-rules.md
│                   ├── filesystem-layout-rules.md
│                   ├── contract-rules.md
│                   ├── acceptance-rules.md
│                   ├── goal-driven-development-rules.md
│                   ├── style-rules.md
│                   └── review-checklist.md
└── tests/
    └── test_validate_writing_tech_specs.py
```

- `.agents/plugins/marketplace.json` 让 `codex plugin marketplace add ...` 可以通过标准 marketplace 命令安装 `plugins/codex-write-specs/`
- `plugins/codex-write-specs/.codex-plugin/plugin.json` 声明 plugin package、`Interactive` 能力、skill 路径和 command 路径
- `plugins/codex-write-specs/commands/writing-tech-specs.md` 提供主要的 `/writing-tech-specs` slash command
- `plugins/codex-write-specs/commands/codex-write-specs.md` 提供 `/codex-write-specs` plugin 名别名
- `plugins/codex-write-specs/skills/writing-tech-specs/SKILL.md` 是 skill 入口和触发面，显式调用方式是 `$codex-write-specs:writing-tech-specs`
- `plugins/codex-write-specs/skills/writing-tech-specs/rules/` 放细化的写作规则和交付前 gate
- 根目录 `.codex-plugin` 和 `skills` 是兼容 legacy 路径的 symlink
- `scripts/validate_writing_tech_specs.py` 负责仓库自检、spec 校验和发送前泄露门禁
- `tests/test_validate_writing_tech_specs.py` 覆盖校验器行为

## 本地校验

仓库内置了一个本地校验脚本：`scripts/validate_writing_tech_specs.py`。

支持四种模式：

```bash
python3 scripts/validate_writing_tech_specs.py repo-check
python3 scripts/validate_writing_tech_specs.py spec-check /path/to/design/index.html
python3 scripts/validate_writing_tech_specs.py checklist-check /path/to/design/checklist.json
python3 scripts/validate_writing_tech_specs.py preflight-send /path/to/design/index.html
```

四种模式分别检查：

- `repo-check`：仓库自检，检查 plugin manifest、`README.md`、`SKILL.md`、`rules/`、本地链接，以及规则文件清单是否漂移
- `spec-check`：检查 Markdown 或 HTML 的必要结构和高置信坏味道，例如需求复述、阶段描述不具体、验收空话、静默成功式兜底
- `checklist-check`：检查执行跟踪是否为 JSON，且每个条目都有 spec 链接和完成信号
- `preflight-send`：在把 spec 发给任何 API 前做泄露门禁，阻断明显的密钥、私有绝对路径，以及自定义敏感词/域名

可选的门禁配置：

可以在 spec 附近放一个 `.writing-tech-specs-guard.json`，或者通过 `--config` 显式传入。

```json
{
  "blocked_terms": ["AlphaSecretProject"],
  "blocked_domains": ["internal.example.com"],
  "blocked_path_prefixes": ["/mnt/private/"],
  "blocked_repo_names": ["private-strategy-repo"]
}
```

退出语义：

- 出现 `ERROR` 会返回非零，适合阻断 CI 或 API 发送
- `WARN` 只表示设计味道提示，本身不会失败
