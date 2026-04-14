# Required Sections in spec.md

Every architecture/design spec in `spec.md` must contain all of the following in this order. Do not skip sections.

Implementation plans that define a concrete system change can use the same full template.

Workflow plans, migration plans, rollout plans, and cutover plans should use the same discipline, but only the sections that actually apply. Do not invent interfaces, schemas, storage ownership, or runtime behavior just to satisfy a template.

For plan-first documents that coordinate an existing system rather than redefine it:
- always keep `Problem and Goal`, `Scope and Non-Goals`, `Core Decisions`, `Failure Cases and Acceptance`, and `Implementation Phases`
- include `System Boundaries`, `Source of Truth Declaration`, `Runtime Flows`, and `Data and Interface Contracts` only when the plan changes or depends on those things materially

When editing an existing canonical spec set, update the existing files in place unless there is a concrete reason the file/package structure itself is wrong. Do not create a second parallel spec set just to describe a revision.

---

## 1. Problem and Goal

Two to five sentences. State what breaks or what is missing without this system.
Do not open with background history or motivation paragraphs.

Bad:
> Memory systems have existed for decades. Agents need context. Various approaches have been tried...

Good:
> Agents lose user preferences and project constraints across sessions. This system provides a layered local memory store with deterministic startup loading and periodic consolidation.

---

## 2. Scope and Non-Goals

Two explicit lists. What is in V1. What is explicitly out of V1.

```
In scope:
- startup loading
- write evidence
- dreaming (manual trigger)

Out of scope (V1):
- scheduled dreaming
- multi-host sync
- graph relationships
```

Every item excluded from V1 must be named explicitly.
Do not write "future work may include". Name the thing or leave it out.

---

## 3. System Boundaries

Who calls this system. What this system calls. What it does not touch.

Use an ASCII diagram:

```
Claude Code / Codex
  └── calls ──► memfold CLI
                  ├── reads/writes ──► ~/.memfold/ (filesystem)
                  ├── reads/writes ──► memfold.db (SQLite)
                  └── reads/writes ──► qmd/ (index sidecar)
```

---

## 4. Source of Truth Declaration

Required for any system with more than one storage layer.

A table showing which layer owns what, and whether it can be rebuilt from scratch.

| Layer | Owns | Disposable |
|-------|------|------------|
| `stable/*.md` | memory content | No |
| `SQLite` | status, scores, locks | No |
| `boot/bundle.md` | nothing — compiled output | Yes |
| `qmd/` | search indexes | Yes |

Without this table, implementers will invent their own answers when layers disagree.

---

## 5. Core Decisions

A numbered list. Each decision is one paragraph maximum.

Format per decision:
- **What:** the decision
- **Why:** one or two sentences — not a debate transcript
- **Reversal condition:** what would make this wrong

Do not include rejected alternatives unless they are still active risks.
Do not write paragraphs explaining why you considered something and rejected it.

---

## 6. Runtime Flows

One ASCII diagram per flow. Show order, not just components.

For workflow, migration, rollout, or cutover plans, use this section only when a diagram adds real sequencing or branch clarity beyond the phase list.

Required for each flow:
- who initiates
- what is called in what order
- what the success path returns
- what the failure branch does

See [diagram-rules.md](diagram-rules.md) for diagram format requirements.

---

## 7. Data and Interface Contracts

See [contract-rules.md](contract-rules.md) for required format.

For workflow, migration, rollout, or cutover plans, include this section only when the plan introduces or changes an interface, schema, state machine, or storage write behavior. Do not manufacture contract text for unchanged surfaces.

Every data object must have a minimum field table.
Every CLI command must have parameters, success return, and named error codes.

---

## 8. Failure Cases and Acceptance

See [acceptance-rules.md](acceptance-rules.md) for required format.

Every critical capability must have a checkable completion signal.
Zero-tolerance behaviors must be written as exact zeros.

---

## 9. Implementation Phases

A short ordered list. Each phase has a completion signal and a blocking dependency.

For planning documents, this section is the execution plan. It must describe distinct work slices, not restate the problem statement in phase form.

```
Phase 1: core write path
  Includes: config, state, memory_fs, mutations, boot, evidence
  Done when: init runs cleanly; write-evidence lands in SQLite and JSONL
  Blocks: phase 2 depends on stable write path

Phase 2: retrieval and consolidation
  Includes: retrieval, qmd_adapter, feedback, dreaming
  Done when: dreaming runs without error; tombstone blocks re-promotion
  Blocks: phase 3 depends on dreaming output
```

"Done when" must be an observable behavior, not "code is written".
If two phases say the same thing with different wording, merge them.
If a phase entry re-explains system architecture instead of describing what lands in that phase, rewrite it.

---

## Incremental Revision Guidance

Apply this only when revising an existing canonical design. This is conditional guidance, not a universal required section for every new `spec.md`.

When the task is to update an existing design:

1. Identify which parts of the old design remain correct.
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
- schema/object/file names reused elsewhere

If you change a contract in one file but leave its old name or behavior described elsewhere, the revision is incomplete.
