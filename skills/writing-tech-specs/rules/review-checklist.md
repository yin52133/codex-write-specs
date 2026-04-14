# Review Checklist

Run this before handing off the spec. Every unchecked applicable item means the spec is not done.

## Contracts

- [ ] Every CLI command has defined parameters, success return, and error codes with names
- [ ] Every persistent data object has a minimum field table
- [ ] Every enum field lists all valid values
- [ ] State transitions are defined: what triggers each, who is responsible
- [ ] Source of truth is declared for each storage layer
- [ ] Deletion model is declared for each data type
- [ ] Cross-storage write order is explicit when multiple layers are touched

## Flows

- [ ] Every runtime flow has an ASCII diagram showing call order
- [ ] Every diagram shows arrows, not just boxes
- [ ] Every diagram shows the failure branch if behavior differs from success path
- [ ] No diagram is used where a table or list would be clearer

## Acceptance

- [ ] Every critical capability has a checkable completion signal
- [ ] Zero-tolerance behaviors are written as exact zeros
- [ ] No acceptance criterion uses "works correctly", "should be stable", or "fast enough"
- [ ] Completion signals describe observable behavior, not implementation state

## Scope

- [ ] V1 inclusions are listed explicitly
- [ ] V1 exclusions are listed explicitly by name
- [ ] Implementation phases have observable done signals
- [ ] Each phase describes a distinct work slice instead of restating scope or architecture

## Incremental Updates Only

Apply this section only when the task revises an existing canonical design.

- [ ] Still-correct structure and sections were preserved
- [ ] Every impacted historical reference/link/example was updated in the same pass

## Cleanliness

- [ ] No section exists only to explain why something was considered and rejected
- [ ] No reference entry is defensive or self-justifying
- [ ] No filler header with no content under it
- [ ] No "in the future we might..." language
- [ ] Conclusions come before reasoning in every paragraph
- [ ] No decision is repeated across adjacent prose, bullets, and phases without net-new information
- [ ] No section paraphrases the user request or previous section as filler
