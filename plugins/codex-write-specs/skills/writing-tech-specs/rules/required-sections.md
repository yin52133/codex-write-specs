# Default Sections for a Main Technical Spec

When you are using the default main-spec package, write the main entry as `index.html` and keep the following sections in this order.
When the project already has a working canonical structure, preserve the equivalent section set in place instead of inventing a second parallel layout.

Implementation plans that define a concrete system change can use the same section set.

Workflow plans, migration plans, rollout plans, and cutover plans should keep the same discipline, but only include sections that materially apply. Do not invent interfaces, schemas, storage ownership, or runtime behavior just to satisfy a template.

For plan-first documents that coordinate an existing system rather than redefine it:
- always keep `Problem and Goal`, `Scope and Non-Goals`, `Core Decisions`, `Failure Cases and Acceptance`, and `Implementation Phases or Rollout Steps`
- include boundaries, ownership, flows, and contracts only when the plan changes them or relies on them materially

When editing an existing canonical spec set, update the existing files in place unless there is a concrete reason the file/package structure itself is wrong. Do not create a second parallel spec set just to describe a revision.

For HTML output:
- `index.html` carries the main section set
- each major submodule can have a linked `modules/*.html` page
- each section linked from another page must have a stable `id`
- use Mermaid diagrams when order, relationships, state transitions, or architecture boundaries need visual detail
- keep execution tracking in `checklist.json` when a checklist is part of the deliverable

---

## 1. Problem and Goal

Two to five sentences. State what breaks or what is missing without this change.
Do not open with background history or motivation paragraphs.

Bad:
> The team has discussed reliability for a long time. Several models have been considered, and the industry has many examples...

Good:
> Retry handoff can process the same job twice after lease expiry. This change makes ownership transfer deterministic, observable, and safe to resume.

---

## 2. Scope and Non-Goals

Two explicit lists. What is in this revision, and what is explicitly out.

```
In scope:
- deterministic lease handoff
- retry ownership marker
- observable recovery path

Out of scope:
- cross-region failover
- new admin UI
- queue vendor replacement
```

Every excluded item should be named explicitly.
Do not write "future work may include". Name the thing or leave it out.

---

## 3. System Boundaries

Who calls this system. What this system calls. What it does not own.

Use a Mermaid architecture or flow diagram when boundaries are new, changed, ambiguous, or otherwise materially important to implementation in HTML output.
If an existing canonical boundary or architecture diagram already covers the unchanged structure, reference it or update it in place instead of redrawing the same picture in every parallel or iterative document.
Do not add a filler boundary diagram to a workflow, migration, rollout, or cutover plan that only sequences already-understood systems.

```
Client
  └── calls ──► API service
                    ├── reads/writes ──► primary database
                    ├── publishes ────► job queue
                    └── stores ───────► object storage
```

---

## 4. Ownership or Source of Truth

Required when more than one system or storage layer is involved.

Show which layer owns which facts, and which layers are derived or disposable.

| Layer | Owns | Rebuildable |
|-------|------|-------------|
| Primary database | operational state | No |
| Object storage | exported artifacts | No |
| Search index | query acceleration only | Yes |
| Cache | request acceleration only | Yes |

Without this table, implementers will guess what wins when layers disagree.

---

## 5. Core Decisions

A numbered list. Each decision is one short paragraph maximum.

Format per decision:
- **What:** the decision
- **Why:** one or two sentences
- **Reversal condition:** what would make this wrong

Do not turn this section into a design diary.
Do not include rejected alternatives unless they are still active risks.

---

## 6. Runtime Flows

One diagram per meaningful flow. Show order, not just components.

For workflow, migration, rollout, or cutover plans, use this section only when a diagram adds real sequencing or branch clarity beyond the step list.

Required for each flow:
- who initiates
- what is called in what order
- what success returns or changes
- what the failure branch does

See [diagram-rules.md](diagram-rules.md) and [mermaid-uml-rules.md](mermaid-uml-rules.md) for diagram format requirements.

---

## 7. Data and Interface Contracts

See [contract-rules.md](contract-rules.md) for required format.

Include this section when the change introduces or modifies an interface, schema, state machine, ownership rule, or write behavior.
Do not manufacture contract text for unchanged surfaces.
Every changed persistent data object must have a minimum field table.
Every changed command, API, or runtime entry must define inputs, success output, and named error behavior.

If the change introduces new package boundaries, tool-local directories, or non-trivial output trees, add a `Filesystem Layout` subsection here or use a companion `modules/filesystem-layout.html`.
See [filesystem-layout-rules.md](filesystem-layout-rules.md) for the required root declaration, tree or prefix layout, and ownership format.

---

## 8. Failure Cases and Acceptance

See [acceptance-rules.md](acceptance-rules.md) for required format.

Every critical capability needs a checkable completion signal.
If a behavior must never happen, write it as an exact zero.

---

## 9. Implementation Phases or Rollout Steps

A short ordered list. Each phase or step has a completion signal and a blocking dependency when relevant.

For planning documents, this section is the execution plan. It must describe distinct work slices, not restate the problem statement in phase form.

```
Phase 1: ownership model and write path
  Goal: one worker owns a retry handoff at a time
  Includes: lease record, status update, recovery marker
  Verify: a timed-out job is reclaimed once and only once in the test matrix
  Blocks: retry recovery depends on the ownership record landing first

Phase 2: retry and recovery flow
  Goal: interrupted jobs resume without duplicate execution
  Includes: retry scheduler, reclaim path, operator visibility
  Verify: interrupted jobs resume cleanly and duplicate execution count stays at 0
  Blocks: rollout validation depends on recovery telemetry
```

`Goal` states the outcome of the phase. `Verify` must describe observable behavior, not "code is written".
If two phases say the same thing with different wording, merge them.
If a phase entry re-explains the architecture instead of describing what lands in that phase, rewrite it.

See [goal-driven-development-rules.md](goal-driven-development-rules.md) for assumptions, simplicity boundaries, surgical change boundaries, and phase verification loops.

---

## Incremental Revision Guidance

Apply this only when revising an existing canonical design. This is conditional guidance, not a universal required section for every new `index.html`.

When the task is to update an existing design:
1. Identify which parts remain correct.
2. Preserve that structure and wording where it still matches reality.
3. Replace the wrong part in place:
   - names
   - responsibilities
   - contracts
   - flow order
   - storage relationships
4. Search for all impacted references and update them in the same pass.

Minimum impacted-reference sweep:
- canonical spec files in the same package
- README / docs entry links
- integration docs
- examples and command snippets
- schema, object, event, and file names reused elsewhere

If you change a contract in one place but leave its old name or behavior described elsewhere, the revision is incomplete.
