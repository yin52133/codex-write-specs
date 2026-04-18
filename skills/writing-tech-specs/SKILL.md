---
name: writing-tech-specs
description: Use when writing or revising a technical plan, architecture spec, implementation plan, workflow plan, migration plan, rollout plan, interface contract, schema, state machine, or implementation spec for engineers or the next coding agent.
---

# Writing Technical Specs And Plans

## Overview

Write specs and plans that let an implementer start work without guessing.

This skill is guidance, not a repository-local file policy. Follow the current project's canonical docs, filenames, and section layout when they already work. Introduce new structure only when the existing structure is missing, misleading, or explicitly in scope to change.

## Hard Language Rule

Do not use contrastive slogans such as `不是X，而是Y` or `not X, but Y`.

Bad:
- `重点不是兼容性，而是确定性。`
- `This plan is not about speed, but reliability.`

Good:
- `重点是确定性；兼容性按现有接口处理。`
- `This plan optimizes for reliability. Performance work is out of scope for this revision.`

State the decision directly. Do not manufacture rhetorical reversal for emphasis.

## When to Use

Use this skill when the user wants to:

- write an implementation plan
- write a workflow or process plan for a technical change
- write a migration, rollout, or cutover plan
- write or revise an architecture doc or RFC
- define interfaces, schemas, state machines, or storage rules
- turn requirements into a buildable implementation spec
- update an existing technical spec without rewriting it blindly

Do not use this for:

- narrative status updates
- meeting notes preserved as-is
- generic project-management checklists with no technical design content
- user-facing marketing or launch copy

## Core Rule

A good spec or plan answers these five questions clearly:

1. What problem is being solved?
2. What are the system boundaries?
3. What happens in what order?
4. What data, interfaces, or operational rules are required?
5. How does an implementer know they are done?

If the document cannot answer all five, it is not ready.

## Anti-Repetition Rule

Every paragraph, bullet, table, and phase entry must add net-new information.

Do not:
- restate the same decision in prose, bullets, and phase lists
- paraphrase the user's request just to make the document longer
- repeat motivation or scope language across multiple sections
- restate the same flow in both prose and diagram unless each adds different information
- use implementation phases to re-summarize the system instead of describing distinct work slices

Deletion test:
- if a sentence can be removed without losing a decision, dependency, interface, owner, risk, or done signal, delete it
- if two adjacent bullets say the same thing with different wording, merge them

## Incremental Update Rule

When updating an existing design, default to incremental modification, not parallel rewrite.

Incremental update means:
- keep the existing canonical doc set, file paths, and section structure when they are still correct
- preserve goals, boundaries, flows, and contracts that still match reality
- change only the parts that are actually wrong, stale, or incomplete
- update downstream references in the same pass when a changed term, contract, or flow appears elsewhere

If current runtime behavior still follows the old path while the spec describes the target behavior, mark that boundary explicitly. Do not present target-state contracts as if they are already runnable.

## Output Guidance

Prefer the smallest clear document set:
- one canonical entry document for the change
- optional companion files only when they carry distinct content
- at most one execution tracker, if tracking is part of the requested output
- at most one revision log, if the repo keeps one

Do not force a filename pattern when the project already has a good one.

## Rules

Detailed rules are in the `rules/` directory:

- [Output package guidance](rules/output-package.md) — how to choose file/package shape without forcing local conventions
- [Default section set](rules/required-sections.md) — what a buildable main spec usually needs, and when sections are conditional
- [Diagram rules](rules/diagram-rules.md) — when to draw ASCII, when not to
- [Contract rules](rules/contract-rules.md) — interface, schema, state machine, and storage semantics format
- [Acceptance rules](rules/acceptance-rules.md) — how to write checkable completion criteria
- [Style rules](rules/style-rules.md) — what to exclude, how to keep prose direct, and how to avoid rhetorical filler
- [Review checklist](rules/review-checklist.md) — hard gate before handoff
