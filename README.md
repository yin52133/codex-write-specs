<a id="english"></a>

# codex-write-specs

Language: [English](#english) | [中文](#chinese)

A skill for writing technical plans, workflow specs, and implementation docs that agents can actually build from.

Codex is good at implementation and review. Plans and specs are where agents usually drift: too much motivation, repeated phrasing, vague phases, not enough contracts, and no clear done signal. This skill forces the document to stay buildable without inventing spec-only sections that do not apply.

## The Problem

LLM-written design docs often:

- open with background or motivation instead of the actual breakage
- list modules without call order, ownership, or boundaries
- enumerate states without explicit transitions and triggers
- describe interfaces without success returns and named error codes
- turn process planning into vague sequencing with no blockers or observable phase exits
- repeat the same point in prose, bullets, and phase lists
- write "should work correctly" instead of observable acceptance criteria
- rewrite an existing canonical spec from scratch instead of updating it in place

The result is a document that reads smoothly but does not let the next engineer or agent implement with confidence.

## What This Skill Enforces

### Output Package

The default doc set is:

- `spec.md` for the canonical design
- `changes.md` for revision history only
- `references.md` for decision-to-reference mappings
- optional contract files when a section grows too large

For plan-first work, keep one canonical `spec.md` by default.
Do not create both `plan.md` and `spec.md` if they restate the same thing.
If a migration or rollout section outgrows one screen, split by topic inside the same doc set instead of cloning the plan into a second top-level file.

### Runtime Clarity

The skill requires runtime details to be explicit:

- ASCII diagrams are the default whenever flow or structure matters
- diagram type must match the problem: sequence, state machine, layer, dependency, or data flow
- full diagrams must show the failure branch when behavior differs from success
- Mermaid is allowed only when the user explicitly asks for it

### Contracts and Acceptance

The skill requires checkable contracts:

- CLI or API contracts with parameters, success return, and named error codes
- schema tables with field types, constraints, and enum values
- explicit state machines with triggers and owners
- deletion semantics and cross-storage write order when multiple layers are involved
- acceptance criteria written as observable completion signals
- zero-tolerance thresholds written as exact zeros, not fuzzy percentages

Contract sections are conditional for plan-first docs.
If a workflow, migration, or rollout plan does not introduce or change an interface, schema, state machine, or storage write behavior, it should point to the existing canonical contract instead of inventing a new one.

### Planning Clarity

The skill treats implementation and process planning as first-class outputs:

- implementation plans that define a concrete system change can use the full spec structure
- workflow, migration, rollout, and cutover plans keep the same discipline, but only include sections that materially apply
- `Implementation Phases` is the execution plan, not a summary section
- each phase must describe a distinct work slice with blockers and observable done signals
- if two phases say the same thing with different wording, merge them

### Incremental Revisions

When revising an existing design, the default is incremental modification, not parallel rewrite:

- keep the existing canonical doc set and section structure when they are still correct
- preserve still-correct goals, boundaries, flows, and architecture
- treat older canonical layouts as authoritative unless the package structure itself is wrong
- replace only the wrong part in place, then update downstream links, examples, and names in the same pass
- mark `current shipped` versus `target migration` when the code and target design still differ

### Anti-Repetition

The skill explicitly treats wheel-spinning as a failure mode:

- every paragraph or bullet must add net-new information
- paraphrasing the user's request without adding decisions is not allowed
- phase entries must not re-explain the architecture or scope
- if deleting a sentence does not remove a decision, dependency, contract, or completion signal, it should not be there

### Review Gate

Before handoff, the spec must pass a hard checklist:

- contracts are complete
- flows show real order and failure behavior
- scope is explicit
- incremental-update references stay consistent
- repeated filler and paraphrase loops are removed
- filler, defensive language, and non-buildable prose are removed

## Quick Install In Codex

Paste this into Codex:

```text
Install the `writing-tech-specs` skill from `https://github.com/yin52133/codex-write-specs`.

Requirements:
- use `install-skill-from-github.py` from PATH, not an absolute system path
- install the skill under `skills/writing-tech-specs/`
- verify that `SKILL.md` and the `rules/` files exist after install
- then show me two example invocations: one for an implementation plan and one for a migration plan
```

## Usage

Place the skill in your Codex skill directory:

```text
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

Then invoke it when writing or revising specs and plans:

```text
/writing-tech-specs write a spec for the memory loading system
/writing-tech-specs write an implementation plan for the new retrieval pipeline
/writing-tech-specs write a migration plan from local JSON to SQLite
/writing-tech-specs write a rollout plan for the SQLite cutover, referencing existing contracts instead of redefining them
/writing-tech-specs update the existing retrieval spec for the new storage layout
```

## Structure

`SKILL.md` is the entry point. It defines when to use the skill, the core rule, the anti-repetition rule, and the incremental-update default.

The `rules/` directory contains the detailed formatting and handoff rules:

| File | Covers |
|------|--------|
| `output-package.md` | package layout, split triggers, canonical file set, and no-duplicate plan guidance |
| `required-sections.md` | the nine required sections, conditional plan sections, and incremental revision guidance |
| `diagram-rules.md` | ASCII default, diagram types, precision levels, Mermaid mapping |
| `contract-rules.md` | CLI/API contracts, schema tables, state machines, deletion semantics, write order, and when contract sections are conditional |
| `acceptance-rules.md` | checkable completion criteria and zero-tolerance thresholds |
| `style-rules.md` | naming, exclusions, anti-repetition rules, and incremental-update writing rules |
| `review-checklist.md` | final handoff gate, including incremental-update and anti-repetition checks |

---

<a id="chinese"></a>

# codex-write-specs（中文说明）

语言切换：[English](#english) | [中文](#chinese)

一个让代理写出可直接指导实现的技术方案、流程规划和实施文档的 skill。

Codex 在实现和 review 上通常没问题，真正容易跑偏的是方案和 plan：背景太多、车轱辘话太多、阶段划分太虚、契约太少、完成信号不明确。这个 skill 的目标就是把文档强行拉回“可施工”的状态，同时不逼文档去捏造并不适用的 spec 段落。

## 问题在哪

LLM 写设计文档时常见的问题是：

- 开头先铺背景和动机，而不是先说清楚到底哪里坏了
- 列了模块，但没有调用顺序、责任归属和系统边界
- 列了状态，但没有显式写出转换关系和触发条件
- 写了接口，却没有成功返回和具名错误码
- 写流程规划时只有模糊顺序，没有 blocker 和可观测的阶段完成信号
- 同一个点在散文、列表、phase 里反复换皮重说
- 写“应该正常工作”，而不是可观测的验收标准
- 修改既有 canonical spec 时，整套重写，而不是原地增量修订

结果就是文档读起来顺，但下一位工程师或代理还是没法放心开工。

## 这个 Skill 强制什么

### 输出包

默认文档包结构是：

- `spec.md`：canonical design 文档
- `changes.md`：只记录修订历史
- `references.md`：只记录设计决策与参考资料的映射
- 当某一节过大时，拆分出独立 contract 文件

如果这次工作本质上是写 plan，默认也只保留一个 canonical `spec.md`。
不要同时写 `plan.md` 和 `spec.md`，然后两边重复同一套内容。
如果 migration 或 rollout 的某一节过长，就在同一套文档里按 topic 拆分，不要再复制出第二份顶层 plan。

### 运行时清晰度

凡是流程或结构重要的地方，都必须写清楚：

- 默认使用 ASCII 图，而不是拿散文代替流程
- 图类型要和问题匹配：时序图、状态机、分层图、依赖图、数据流图
- 只要成功和失败路径不同，完整图里就必须画出失败分支
- Mermaid 不是默认选项，只有用户明确要求时才使用

### 契约和验收

所有关键约束都必须可检查：

- CLI/API 契约必须包含参数、成功返回、具名错误码
- schema 表必须写字段类型、约束、枚举值
- 状态机必须写清触发条件和责任方
- 多存储层系统必须声明删除语义和跨层写入顺序
- 验收标准必须写成可观测的完成信号
- 零容忍门槛必须写成精确的零，不能写模糊百分比

对 plan-first 文档来说，契约段是条件启用的。
如果 workflow、migration 或 rollout 计划并没有引入或改变接口、schema、状态机或写入行为，就应该引用现有 canonical contract，而不是硬写一份新的。

### 规划清晰度

这个 skill 把 implementation / process planning 当成一等输出：

- 定义具体系统变更的 implementation plan 可以走完整 spec 结构
- workflow、migration、rollout、cutover plan 保持同样的严谨度，但只保留真正适用的章节
- `Implementation Phases` 就是执行计划，不是总结段
- 每个 phase 必须是一个独立工作切片，要写 blocker 和可观测的 done signal
- 如果两个 phase 只是不同措辞地说同一件事，就合并

### 增量修订

如果是在修改既有设计，默认做增量修订，不做平行重写：

- 现有 canonical 文档包和章节结构如果还是对的，就保留
- 目标、边界、流程、架构里仍然正确的部分要保留
- 旧版 canonical layout 如果本身没错，就按旧布局继续修，不强行改成新的默认包结构
- 只在原位置替换真正错误、过时或缺失的部分，并在同一轮里更新相关链接、示例、名称
- 如果代码现在还在跑旧接口，而文档写的是目标接口，要明确标记 `current shipped` 和 `target migration`

### 反车轱辘话

这个 skill 明确把“重复复述”当成失败模式处理：

- 每一段、每一个 bullet 都必须提供净新增信息
- 只是把用户原话换个说法，不算内容
- phase 不能用来重复解释架构或 scope
- 如果删掉一句话后，文档没有损失 decision、dependency、contract 或 completion signal，那这句话就不该存在

### 交稿前硬门槛

交稿前必须通过一轮硬性检查：

- 契约完整
- 流程图体现真实顺序和失败行为
- 范围明确
- 增量修订相关的历史引用保持一致
- 重复填充和同义改写循环被删干净
- 去掉填充段落、防御性语言和无法指导施工的描述

## Codex 快速安装

把下面这段直接贴给 Codex：

```text
帮我从 `https://github.com/yin52133/codex-write-specs` 安装 `writing-tech-specs` 这个 skill。

要求：
- 使用 PATH 里的 `install-skill-from-github.py`，不要写死系统绝对路径
- 安装到 `skills/writing-tech-specs/`
- 安装后确认 `SKILL.md` 和 `rules/` 目录都存在
- 最后给我两个调用示例：一个 implementation plan，一个 migration plan
```

## 用法

把这个 skill 放进 Codex 的 skill 目录：

```text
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

写新 spec、流程规划，或修改旧 spec 时这样调用：

```text
/writing-tech-specs write a spec for the memory loading system
/writing-tech-specs write an implementation plan for the new retrieval pipeline
/writing-tech-specs write a migration plan from local JSON to SQLite
/writing-tech-specs write a rollout plan for the SQLite cutover, referencing existing contracts instead of redefining them
/writing-tech-specs update the existing retrieval spec for the new storage layout
```

## 结构

`SKILL.md` 是入口文件，定义了什么时候该用这个 skill、核心判断标准、反重复规则，以及增量修订的默认策略。

`rules/` 目录放具体格式规则和交稿前检查规则：

| 文件 | 作用 |
|------|------|
| `output-package.md` | 文档包结构、拆分条件、canonical 文件集合，以及避免重复 plan 文件的约束 |
| `required-sections.md` | 九个必写节、plan 的条件章节规则，以及增量修订时的更新要求 |
| `diagram-rules.md` | ASCII 默认规则、图类型、精度层级、Mermaid 对应方式 |
| `contract-rules.md` | CLI/API 契约、schema 表、状态机、删除语义、写入顺序，以及契约段何时条件启用 |
| `acceptance-rules.md` | 可检查的完成标准与零容忍门槛 |
| `style-rules.md` | 命名、应排除内容、反重复规则、增量修订时的写法约束 |
| `review-checklist.md` | 最终交稿检查清单，包括增量修订和反重复检查项 |

## Star History

[![Star History Chart](https://api.star-history.com/svg?repos=yin52133/codex-write-specs&type=Date)](https://www.star-history.com/#yin52133/codex-write-specs&Date)
