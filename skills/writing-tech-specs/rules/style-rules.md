# Style Rules

## Conclusion Placement

Put the decision or rule first. Put the reasoning after.

Bad:
> We considered several approaches. After discussion, we decided that using append-only JSONL would be simpler. Therefore, evidence files are append-only.

Good:
> Evidence files are append-only JSONL. Rationale: simpler recovery, no partial-write risk.

## Naming

Prefer names that reveal function immediately.

Good: `长期记忆`, `工作记录`, `历史档案`, `启动包`
Good: `stable-memory`, `work-evidence`, `boot-bundle`

Bad: names that require two paragraphs of explanation before they make sense
Bad: names that sound architectural but hide responsibility

If a name still needs explanation after reading it, rename it.

## What to Exclude

Do not include:

- history of the discussion or design iterations
- rejected alternatives unless they are still active risks
- paragraphs explaining "why we considered X" when X was not chosen
- self-justifying language about plagiarism, licensing, attribution
- reference entries that do not map to a specific decision
- filler sections with a heading but no content under it
- motivation paragraphs before the problem statement
- "in the future we might..." language

If a paragraph does not help an implementer make a decision or understand a constraint, delete it.

## Anti-Repetition

Every paragraph or bullet must add net-new information.

Allowed additions:
- a new decision
- a new constraint
- a new dependency
- a new owner or caller
- a new interface detail
- a new acceptance signal

Bad:
- saying the same conclusion in prose and then repeating it in bullets
- rewriting the user's prompt in more formal language without adding decisions
- repeating the same scope statement in `Problem`, `Core Decisions`, and `Implementation Phases`
- describing a flow in prose right above a diagram when the prose adds nothing the diagram does not already show
- using each phase to re-explain the architecture instead of defining distinct execution slices

Good:
- `Problem` says what breaks
- `Runtime Flows` shows call order and failure behavior
- `Implementation Phases` says what lands first, what blocks next, and what observable state proves the phase is done

Wheel-spinning test:
- if deleting a sentence does not remove a decision, dependency, contract, or completion signal, delete it
- if two neighboring bullets differ only in wording, keep the sharper one

## Incremental Updates

Incremental update means revising the existing canonical design in place.

Good:
- Keep the original architecture and flow sections that are still correct
- Replace only the sections whose names, duties, data model, or order are wrong
- Make design changes locally, but propagate every affected reference

Bad:
- Rewriting the whole spec package because one layer changed
- Creating a new parallel terminology set beside the old one
- Changing a design term in one section but leaving the old term in links, examples, or neighboring specs
- Calling a full redesign "incremental" after discarding the old structure

If a design change affects one concept with many references, the scope is still incremental if the concept boundary is local and every impacted reference is updated in the same pass.

## References Format

Each reference entry must answer: "what did we take from this, and where does it show up?"

```
## ProjectName

What it does well: [one sentence]
Maps to: [decision name or section in spec.md]
```

Do not write:
- "we were inspired by"
- "this is independent of"
- "no code was copied from"

## Section Headers

Headers should name the thing, not label it.

Bad: `## Storage`
Good: `## Storage: SQLite owns state, filesystem owns content`

Bad: `## Dreaming`
Good: `## Dreaming: four-phase consolidation triggered by session gate`

A header that requires reading the section to understand what it covers needs rewording.

## Default Style

- concise
- technical
- explicit
- low-fluff
- human-readable before agent-readable

Prefer tables over prose for contracts.
Prefer ASCII diagrams over prose for flows.
Prefer direct rules over explanatory paragraphs.
