# Review Checklist

Run this before handing off the spec. Every unchecked applicable item means the spec is not done.

## Package Shape

- [ ] There is exactly one canonical entry document for this change
- [ ] Companion files exist only when they add distinct information
- [ ] Execution tracking appears in at most one place, if tracking is part of the deliverable
- [ ] Revision history lives in the repo's existing canonical location, if such a location exists
- [ ] No duplicate plan/spec/status documents restate the same content

## Contracts

- [ ] Every changed runtime entry has defined inputs, outputs, and error behavior
- [ ] Every changed persistent data object has a minimum field table
- [ ] Every enum field lists all valid values
- [ ] State transitions are defined when stateful behavior exists
- [ ] Ownership or source of truth is declared when multiple layers interact
- [ ] Deletion or retention model is declared when data removal, hiding, or replay blocking matters
- [ ] Cross-system write order is explicit when multiple layers are touched

## Flows

- [ ] Every important runtime flow has a diagram when order or branching matters
- [ ] Every diagram shows arrows, not just boxes
- [ ] Every full diagram shows the failure branch if behavior differs from success
- [ ] No diagram is used where a table or list would be clearer

## Acceptance

- [ ] Every critical capability has a checkable completion signal
- [ ] Zero-tolerance behaviors are written as exact zeros
- [ ] No acceptance criterion uses vague phrases such as "works correctly" or "fast enough"
- [ ] Completion signals describe observable behavior, not implementation state

## Scope and Phasing

- [ ] In-scope work is listed explicitly
- [ ] Out-of-scope work is listed explicitly
- [ ] Phases or rollout steps have observable done signals where applicable
- [ ] Each phase describes a distinct work slice instead of restating architecture or scope

## Incremental Updates Only

Apply this section only when the task revises an existing canonical design.

- [ ] Still-correct structure and sections were preserved
- [ ] Every impacted link, example, and neighboring reference was updated in the same pass
- [ ] Current runtime behavior was checked against the revised spec when relevant
- [ ] Every spec-versus-runtime mismatch was either resolved or marked explicitly

## Cleanliness

- [ ] No section exists only to explain why something was considered and rejected
- [ ] No reference entry is defensive or self-justifying
- [ ] No filler header exists without substance
- [ ] No `不是X，而是Y` / `not X, but Y` phrasing appears
- [ ] Conclusions come before reasoning in each paragraph
- [ ] No decision is repeated across adjacent prose, bullets, and phases without net-new information
- [ ] No section paraphrases the user request or previous section as filler
