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

## Rules

Detailed rules are in the `rules/` directory:

- [Output package structure](rules/output-package.md) — what files to produce, when to split
- [Required sections](rules/required-sections.md) — what every spec.md must contain, in order
- [Diagram rules](rules/diagram-rules.md) — when to draw ASCII, when not to
- [Contract rules](rules/contract-rules.md) — CLI, schema, deletion semantics format
- [Acceptance rules](rules/acceptance-rules.md) — how to write checkable completion criteria
- [Style rules](rules/style-rules.md) — what to exclude, conclusion placement, naming
- [Review checklist](rules/review-checklist.md) — hard gate before handing off
