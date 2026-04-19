# Output Package Guidance

Default to the smallest document set that can carry the change clearly.
Generalized does not mean structure-free.

## Start From Existing Conventions

If the repository already has a canonical place for specs, plans, change logs, or task tracking, keep it.
Do not invent a new package shape just because this skill shows a possible pattern.

## Default Package When No Canonical Shape Exists

If no convention exists, start with this default package:

- `spec.md` — main document: problem, scope, flows, contracts, acceptance, phases
- `changes.md` — revision log only, when revision history is part of the deliverable and the repo has no existing canonical location
- `references.md` — references and design-decision mappings only, when external references are requested or materially used

For plan-first work, keep one canonical `spec.md` unless a separate file is genuinely needed for audience or size.
Do not create both `plan.md` and `spec.md` if they restate the same content.

## Common Package Shapes

Small changes:
- one main design or plan document

Medium changes:
- one main document
- one or two companion files for large contracts or rollout details

Large systems:
- one canonical entry document
- topic files grouped by domain or phase when the main document becomes hard to scan

## Optional Contract Files

Add a companion contract file when a section in the main document becomes too large to scan in one pass.

Common examples:
- `cli-contract.md`
- `api-contract.md`
- `interface-contracts.md`
- `schema.md`
- `filesystem-layout.md`
- `state-machine.md`
- `rollout.md`
- `host-integration.md`

Use `filesystem-layout.md` when the change creates or reorganizes a tool-local subtree, output bundle, or ownership boundary between code, config, docs, tests, and generated artifacts.

## Useful Companion Files

Use companion files only when they prevent clutter or ambiguity.

Common examples:
- `references.md`
- the repository's existing revision-log file, when one already exists
- a task or checklist file only when execution tracking is part of the requested deliverable

## One Source Per Purpose

Keep exactly one canonical source for each purpose:
- one main spec or plan
- one execution tracker, if any
- one revision log, if any

Bad patterns:
- two top-level documents that restate the same content
- two status trackers that disagree about progress
- a top-level file per minor decision

## Spec and Execution Tracker Relationship

When a project uses both a canonical spec and an execution tracker (checklist, task list, or equivalent), the relationship is strictly one-way:

- the spec is the source of truth for design; the tracker reflects implementation status only
- spec changes first; tracker reflects consequences in the same pass
- a tracker item never drives a spec change; only the reverse is valid

When a spec change affects an area that is not yet implemented, mark the affected tracker item with a `spec_delta` flag (or equivalent signal in the tracker's format) to indicate that the spec and the implementation are temporarily out of sync. The notes for that item must describe what changed and what the implementation needs to do to catch up.

Clear `spec_delta` when the implementation lands and resolves the delta. `spec_delta` does not block other tracker items; it is a signal for implementers and reviewers only.

When updating a spec, always audit the tracker in the same pass and update or flag every item touched by the spec change.

## Split Triggers

Split content into a companion file when:
- one section becomes hard to scan in a normal review pass
- a contract needs tables or examples that would bury the main flow
- rollout or migration steps are detailed enough to distract from the core design
- one section requires sustained scrolling just to read it end to end

Do not split just to create the appearance of structure.

## Numbered Files for Large Systems

For systems with many independent subsystems, number topic files by domain or phase under one canonical entry point.

Good:
- `01-overview.md`
- `02-storage.md`
- `03-runtime-flows.md`
- `04-cutover.md`

Bad:
- one top-level file per minor decision
- `spec.md` plus `migration-plan.md` that repeats the same plan
- `spec.md` plus `workflow.md` that mirrors the same execution steps
