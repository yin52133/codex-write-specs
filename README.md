<a id="english"></a>

# codex-write-specs

Language: [English](#english) | [中文](#chinese)

A Codex skill for writing technical specs and plans that an engineer or the next agent can implement without guessing.

## What this skill emphasizes

- direct problem statements instead of background-heavy openings
- explicit boundaries, ownership, call order, and failure branches
- checkable contracts and observable acceptance criteria
- incremental revision of existing canonical docs instead of blind rewrites
- one strongest version of each point; no filler or paraphrase loops
- guidance first: adapt to the current repo's conventions instead of forcing a local file pattern
- direct language; avoid `不是X，而是Y` / `not X, but Y` rhetoric

## Included guidance

`SKILL.md` is the entry point.

The `rules/` directory covers:

| File | Covers |
|------|--------|
| `output-package.md` | how to choose doc/package shape without forcing local conventions |
| `required-sections.md` | default section set for a buildable main spec |
| `diagram-rules.md` | when to use ASCII diagrams and how detailed they should be |
| `contract-rules.md` | interface, schema, state machine, and storage semantics |
| `acceptance-rules.md` | checkable completion criteria and zero-tolerance wording |
| `style-rules.md` | direct prose, anti-repetition rules, and wording constraints |
| `review-checklist.md` | final handoff gate |

## Install in Codex

Paste this into Codex:

```text
Install the `writing-tech-specs` skill from `https://github.com/yin52133/codex-write-specs`.

Requirements:
- use `install-skill-from-github.py` from PATH, not an absolute system path
- install the skill under `skills/writing-tech-specs/`
- verify that `SKILL.md` and the `rules/` files exist after install
- then show me two example invocations: one for an implementation plan and one for a migration plan
```

## Usage examples

```text
/writing-tech-specs write an implementation plan for a retry-safe job processor
/writing-tech-specs write a migration plan from a polling workflow to event-driven processing
/writing-tech-specs write a rollout plan for a schema change with canary checks
/writing-tech-specs update the existing storage spec for the new ownership model
```

---

<a id="chinese"></a>

# codex-write-specs（中文说明）

语言切换：[English](#english) | [中文](#chinese)

这是一个用于编写技术方案、实施计划、迁移计划和架构说明的 Codex skill，目标是让工程师或下一个 agent 不靠猜也能直接开工。

## 这个 skill 强调什么

- 先直接写问题，不先铺背景
- 边界、所有权、调用顺序、失败分支都要写清楚
- 契约和验收标准必须可检查
- 修改旧文档时默认做增量修订，不做整套重写
- 每个点只保留一个最强表达，不写车轱辘话
- 以指导为主：优先适配当前仓库已有约定，不强推本地文件命名模板
- 语言直接，避免 `不是X，而是Y` 这种反转句式

## 包含的规则文件

`SKILL.md` 是入口。

`rules/` 目录分别负责：

| 文件 | 说明 |
|------|------|
| `output-package.md` | 如何选择文档形态，而不是强制某套本地文件结构 |
| `required-sections.md` | 一份可施工主文档通常需要哪些章节 |
| `diagram-rules.md` | 什么时候该画 ASCII 图，图要画到什么精度 |
| `contract-rules.md` | 接口、schema、状态机、存储语义如何写清楚 |
| `acceptance-rules.md` | 如何写可检查的完成信号和零容忍约束 |
| `style-rules.md` | 直接表达、反重复、禁用措辞 |
| `review-checklist.md` | 最终交付前的硬检查 |

## 在 Codex 里安装

把下面这段直接贴给 Codex：

```text
帮我从 `https://github.com/yin52133/codex-write-specs` 安装 `writing-tech-specs` 这个 skill。

要求：
- 用 PATH 里的 `install-skill-from-github.py`，不要写系统绝对路径
- 安装到 `skills/writing-tech-specs/`
- 安装后确认 `SKILL.md` 和 `rules/` 目录里的规则文件都在
- 然后给我两个调用示例：一个 implementation plan，一个 migration plan
```

## 使用示例

```text
/writing-tech-specs write an implementation plan for a retry-safe job processor
/writing-tech-specs write a migration plan from a polling workflow to event-driven processing
/writing-tech-specs write a rollout plan for a schema change with canary checks
/writing-tech-specs update the existing storage spec for the new ownership model
```
