# Goal-Driven Development Rules

Use this when a spec or plan turns a request into implementation work.

The goal is to prevent vague plans, speculative designs, and broad edits that cannot be verified. Every implementation slice should have a clear reason to exist and a concrete check that proves it is done.

## Assumptions and Tradeoffs

Before writing implementation phases, state the assumptions that affect the design.

Include an assumption only when it changes a boundary, contract, phase order, or verification step. Do not add generic assumptions that have no implementation consequence.

When more than one interpretation is plausible:
- name the interpretations
- choose the one the spec uses
- state what would change if the choice is wrong

If the request is materially ambiguous and the ambiguity cannot be resolved from repository context, stop and ask for the missing decision. Do not hide the ambiguity inside flexible wording.

## Simplicity Boundary

Choose the smallest design that satisfies the stated goal and acceptance criteria.

Do not add:
- features beyond the requested goal
- abstractions for a single current use
- configurability with no named caller or operator
- fallback behavior for impossible states
- future-proof extension points with no implementation owner

If a section exists only to make the design look more general, remove it. If a contract has a field with no current reader, writer, or migration purpose, remove it or mark it as a non-goal.

## Surgical Change Boundary

Every changed file, module, interface, or doc section must trace to one of:
- the stated goal
- a named acceptance criterion
- a required dependency of an implementation phase
- cleanup made necessary by this change

Do not include unrelated refactors, style churn, or adjacent documentation rewrites. If unrelated dead code or stale docs are discovered, mention them as follow-up risk instead of folding them into the current plan.

When the current change creates unused imports, variables, commands, docs, or checklist items, remove or update those artifacts in the same implementation phase.

## Goal-Driven Phase Format

Each phase must be written as a verifiable goal, not an activity label.

Use this format:

```text
Phase 1: deterministic ownership write
  Goal: one worker can own a retry handoff at a time
  Changes: lease record, ownership compare-and-set, reclaim telemetry
  Verify: duplicate reclaim count stays 0 across the recovery test matrix
  Blocks: retry scheduling phase depends on ownership telemetry
```

For bug fixes:
- reproduce the failing behavior first when practical
- name the test or check that fails before the fix
- name the test or check that passes after the fix

For refactors:
- name the behavior that must remain unchanged
- run or define the before-and-after verification
- keep the phase scoped to the refactor boundary

## Verification Loop

A spec is incomplete if its phases rely on phrases such as "make it work", "finish integration", or "validate manually" without naming the expected signal.

For each phase, define:
- what will be checked
- where the check runs
- what result passes
- what result blocks the next phase

If the phase cannot be verified independently, explain which later phase verifies it and why earlier verification is not possible.

## Source Influence

This rule adapts goal-driven execution, simplicity, and surgical-change guidance from:

```text
https://github.com/multica-ai/andrej-karpathy-skills/blob/main/CLAUDE.md
```

The adapted rule is scoped to writing technical specs and implementation plans. It does not replace repository-specific engineering instructions.
