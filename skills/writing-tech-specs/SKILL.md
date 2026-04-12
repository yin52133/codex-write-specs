---
name: writing-tech-specs
description: Use when writing a technical design doc, RFC, architecture spec, interface contract, schema, state machine, or implementation spec for engineers and the next coding agent.
---

# Writing Technical Specs

## Overview

Write specs that let an engineer or the next agent start implementation without guessing.

The document is not a transcript of the discussion. It is a build document.

## When to Use

Use this when the user wants to:

- write an architecture doc
- write an RFC
- define interfaces or CLI contracts
- define database or file schemas
- define state machines or lifecycle rules
- turn requirements into an implementation spec

Do not use this for:

- narrative project updates
- user-facing marketing docs
- meeting notes preserved as-is

## Core Rule

A good spec answers these five questions clearly:

1. What problem is being solved?
2. What are the system boundaries?
3. What happens in what order?
4. What data and interfaces are required?
5. How does an implementer know they are done?

If the spec cannot answer all five, it is not ready.

## Incremental Update Rule

When updating an existing design, default to **incremental modification**, not parallel rewrite.

Incremental update means:
- keep the existing canonical doc set, file paths, and section structure when they are still correct
- preserve still-correct goals, boundaries, flows, and architecture
- change only the parts that are actually wrong, stale, or incomplete

Precedence rule for legacy canonical specs:
- if the existing canonical spec set predates this skill's default package or section layout, treat the legacy layout as authoritative for this update
- do not force an old canonical spec set into the default `spec.md` package or section order just to match this skill
- migrate to the default package or section layout only when the current file/package structure is itself wrong, misleading, or explicitly in scope for the revision

Incremental update is **not** limited to renaming. It may include:
- changing responsibilities between layers or components
- changing data structures or schema contracts
- changing flow order or runtime behavior
- replacing outdated design rules with new ones

But it must stay scoped:
- modify the affected design area, not the whole system by reflex
- do not invent a parallel terminology set unless the old one is being explicitly replaced in the canonical docs
- do not paste conversation terms directly into the spec without reconciling them against the original design

When a changed design point has downstream references, you must audit and update them together:
- README links and architecture entry points
- integration docs
- examples and command snippets
- schema names, file names, and object names
- neighboring spec sections that still describe the old behavior

If current implementation still ships the old interface while the spec describes the target interface, mark that boundary explicitly using `current shipped` vs `target migration`. Do not present target-state contracts as if they are already runnable.

## Rules

Detailed rules are in the `rules/` directory:

- [Output package structure](rules/output-package.md) — what files to produce, when to split
- [Required sections](rules/required-sections.md) — what every spec.md must contain, in order
- [Diagram rules](rules/diagram-rules.md) — when to draw ASCII, when not to
- [Contract rules](rules/contract-rules.md) — CLI, schema, deletion semantics format
- [Acceptance rules](rules/acceptance-rules.md) — how to write checkable completion criteria
- [Style rules](rules/style-rules.md) — what to exclude, conclusion placement, naming
- [Review checklist](rules/review-checklist.md) — hard gate before handing off
