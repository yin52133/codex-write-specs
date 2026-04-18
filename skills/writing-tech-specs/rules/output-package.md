# Output Package Guidance

Default to the smallest document set that can carry the change clearly.

## Start From Existing Conventions

If the repository already has a canonical place for specs, plans, change logs, or task tracking, keep it.
Do not invent a new package shape just because this skill shows a possible pattern.

If no convention exists, prefer:
- one main document for the change
- optional sidecars only when they add distinct information

## Common Package Shapes

Small changes:
- one main design or plan document

Medium changes:
- one main document
- one or two companion files for large contracts or rollout details

Large systems:
- one canonical entry document
- topic files grouped by domain or phase when the main document becomes hard to scan

## Useful Companion Files

Use companion files only when they prevent clutter or ambiguity.

Common examples:
- `interface-contracts.md`
- `schema.md`
- `state-machine.md`
- `rollout.md`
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

## Split Triggers

Split content into a companion file when:
- one section becomes hard to scan in a normal review pass
- a contract needs tables or examples that would bury the main flow
- rollout or migration steps are detailed enough to distract from the core design

Do not split just to create the appearance of structure.
