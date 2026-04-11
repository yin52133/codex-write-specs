# codex-write-specs

A skill for writing technical specs that agents can actually build from.

Codex and Claude Code are good at implementing and reviewing. Design docs are where they go off the rails — repeating context, arguing with themselves, writing three paragraphs where a table would do. This skill fixes that by enforcing a specific output format and a hard review gate.

## The Problem

LLM-written design docs tend to:

- open with motivation paragraphs instead of the problem
- list components without showing call order or dependencies
- describe state enumerations without state machines
- write "should work correctly" instead of checkable acceptance criteria
- mix references with self-justification
- put conclusions after long preambles

The result is a document that reads fine but cannot guide implementation.

## What This Skill Does

Enforces a structured output package:

- `spec.md` with nine required sections in order
- `changes.md` for revision history only
- `references.md` for design decision mappings only
- optional contract files when a section grows too large

Enforces specific formats for:

- ASCII flow diagrams (required for every runtime flow)
- CLI and API contracts (parameters + success return + named error codes)
- data schemas (field tables with types, constraints, and enums)
- state machines (explicit transitions with triggers and owners)
- acceptance criteria (failure example + expected behavior + completion signal)
- zero-tolerance thresholds (written as exact zeros, not percentages)

Enforces a review checklist before handoff — contracts, flows, acceptance, scope, cleanliness.

## Usage

Place the skill in your Codex or Claude Code skill directory:

```
skills/
└── writing-tech-specs/
    ├── SKILL.md
    └── rules/
        ├── output-package.md
        ├── required-sections.md
        ├── diagram-rules.md
        ├── contract-rules.md
        ├── acceptance-rules.md
        ├── review-checklist.md
        └── style-rules.md
```

Then invoke it when writing specs:

```
/writing-tech-specs write a spec for the memory loading system
```

## Structure

`SKILL.md` is the entry point — overview, when to use, core rule, and links to the rules directory.

`rules/` contains the detailed formatting and content rules, each in its own file:

| File | Covers |
|------|--------|
| `output-package.md` | what files to produce, when to split |
| `required-sections.md` | nine required sections with format examples |
| `diagram-rules.md` | when to draw ASCII, when not to |
| `contract-rules.md` | CLI, schema, state machine, deletion semantics |
| `acceptance-rules.md` | checkable criteria, zero-tolerance thresholds |
| `style-rules.md` | what to exclude, conclusion placement, naming |
| `review-checklist.md` | hard gate before handing off |

---

# codex-write-specs（中文说明）

一个让 agent 写出能指导施工的设计文档的 skill。

Codex 和 Claude Code 在实施和 review 代码上表现不错。设计文档是它们容易翻车的地方——重复上下文、自我辩论、三段话能说清楚的事写成一篇文章。这个 skill 通过强制输出格式和硬验收门槛来解决这个问题。

## 问题在哪

LLM 写的设计文档常见问题：

- 开头是大段背景介绍，而不是问题陈述
- 列了组件，但没有调用顺序和依赖关系
- 列了状态枚举，但没有状态机（谁触发哪个转换）
- 写"应该正常工作"而不是可检验的验收标准
- reference 里夹着自我辩护
- 结论藏在长段铺垫之后

结果是一份读起来还行、但没法指导施工的文档。

## 这个 Skill 做什么

强制输出包结构：

- `spec.md` 包含九个必写节，顺序固定
- `changes.md` 只放修订记录
- `references.md` 只放参考项目和设计决策映射
- 节内容超出一屏时拆成独立 contract 文件

强制格式：

- ASCII 流程图（每个运行时流程必须有）
- CLI/API 契约（参数 + 成功返回 + 带名字的错误码）
- 数据 schema（字段表含类型、约束、枚举值）
- 状态机（显式写出触发条件和负责方）
- 验收标准（失败样例 + 期望行为 + 可观测的完成信号）
- 零容忍门槛（写精确的零，不是百分比）

交稿前有硬门槛清单——契约、流程图、验收、范围、内容清洁度。
