# Review Checklist

Run this before handing off the spec. Every unchecked applicable item means the spec is not done.

## Package Shape

- [ ] There is exactly one canonical entry document for this change
- [ ] New design packages default to `index.html`; Markdown is used only as an existing-canonical-doc or explicit fallback
- [ ] Companion files exist only when they add distinct information
- [ ] Execution tracking appears in at most one `checklist.json`, if tracking is part of the deliverable
- [ ] Revision history lives in the repo's existing canonical location, if such a location exists
- [ ] No duplicate plan/spec/status documents restate the same content

## Section Discipline

- [ ] The main entry document follows the repo's canonical section order, or the default section set when no canonical order exists
- [ ] Problem, scope, decisions, acceptance, and phases/rollout steps are all present in the main document or explicit equivalents
- [ ] Boundaries, ownership, flows, and contracts appear whenever the change materially depends on them

## Architecture and Layout

- [ ] A system-boundary or architecture diagram exists when boundaries are new, changed, ambiguous, or materially important to implementation
- [ ] HTML files containing Mermaid diagrams include a Mermaid runtime configuration that renders the diagrams directly
- [ ] `index.html` links to each submodule HTML page when submodule pages exist
- [ ] Existing canonical diagrams were reused or updated in place when still correct; equivalent diagrams were not redrawn in every parallel or iterative document
- [ ] The architecture diagram shows entrypoints, reads/writes, outputs, and unchanged leaves when those boundaries matter
- [ ] A filesystem layout contract exists when the change introduces new directories, non-trivial output bundles, or package boundaries
- [ ] The layout contract uses a stable root declaration plus a tree or prefix layout and ownership rules

## Contracts

- [ ] Every changed runtime entry has defined inputs, outputs, and error behavior
- [ ] Every changed persistent data object has a minimum field table
- [ ] Every enum field lists all valid values
- [ ] State transitions are defined when stateful behavior exists
- [ ] Ownership or source of truth is declared when multiple layers interact
- [ ] Deletion or retention model is declared when data removal, hiding, or replay blocking matters
- [ ] Cross-system write order is explicit when multiple layers are touched
- [ ] Invalid input, missing dependencies, broken preconditions, and contract violations do not silently report success or quietly skip required work
- [ ] Any retry, degradation, skip, or partial-success path is intentional and has explicit trigger, status, visibility, and invariant rules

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
- [ ] Assumptions that affect design, phase order, or verification are stated explicitly
- [ ] Each implementation phase has a goal, scoped changes, verification signal, and blocker/dependency where applicable
- [ ] Phases or rollout steps have observable done signals where applicable
- [ ] Each phase describes a distinct work slice instead of restating architecture or scope
- [ ] No phase includes speculative features, unused configurability, or unrelated refactors

## Incremental Updates Only

Apply this section only when the task revises an existing canonical design.

- [ ] Still-correct structure and sections were preserved
- [ ] Every impacted link, example, and neighboring reference was updated in the same pass
- [ ] Current runtime behavior was checked against the revised spec when relevant
- [ ] Every spec-versus-runtime mismatch was either resolved or marked explicitly
- [ ] If the revision creates or changes pending implementation work in a canonically tracked area, the corresponding tracker item was updated in the same pass
- [ ] Any open spec-to-implementation delta is marked on that tracker item with `spec_delta` (or equivalent) plus the affected spec section
- [ ] No tracker item was added or expanded solely because the spec text was updated to match already-implemented behavior
- [ ] Untouched still-correct canonical text was not rewritten solely to satisfy a style preference

## Cleanliness

- [ ] No section exists only to explain why something was considered and rejected
- [ ] No reference entry is defensive or self-justifying
- [ ] No filler header exists without substance
- [ ] No placating language makes a broken, unsafe, or underspecified requirement sound acceptable
- [ ] No newly written or substantively edited text uses `不是X，而是Y` / `not X, but Y` phrasing
- [ ] Conclusions come before reasoning in each paragraph
- [ ] No decision is repeated across adjacent prose, bullets, and phases without net-new information
- [ ] No section paraphrases the user request or previous section as filler
