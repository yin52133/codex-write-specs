# Style Rules

## Hard Language Rule

Apply this rule to newly written or substantively edited text.
Do not use `不是X，而是Y` or `not X, but Y` constructions.
Write the decision directly.
Do not widen an incremental revision solely to rewrite untouched canonical text for this rule.

Bad:
> 重点不是灵活性，而是可预测性。

Good:
> 重点是可预测性。灵活性不在这次修订范围内。

## Conclusion Placement

Put the decision or rule first. Put the reasoning after.

Bad:
> We considered several approaches. After discussion, append-only storage looked simpler. Therefore, the audit log stays append-only.

Good:
> The audit log stays append-only. Rationale: simpler recovery and lower partial-write risk.

## Truthfulness

Do not write to placate the reader.
If a requirement is broken, contradictory, unsafe, or underspecified, state that directly and explain the constraint.
Do not pretend a design is compatible, safe, or complete when the spec itself shows otherwise.

Bad:
> To preserve compatibility, the pipeline may continue even if required input is missing.

Good:
> Missing required input aborts the run with `INPUT_MISSING`. A continue-on-missing mode is not part of this design.

## Naming

Prefer names that reveal function immediately.

Good: `request-ledger`, `artifact-store`, `deployment-bundle`, `retry-policy`
Bad: names that require two paragraphs of explanation before they make sense

If a name still needs explanation after reading it, rename it.

## What to Exclude

Do not include:
- history of the discussion or design iterations
- rejected alternatives unless they are still active risks
- paragraphs explaining why something was considered when it was not chosen
- defensive language about originality, attribution, or intent
- reassurance or praise aimed at making a weak requirement sound acceptable
- reference entries that do not map to a specific decision
- filler sections with a heading but no substance
- motivation paragraphs before the problem statement
- vague "in the future we might" language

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
- keep the original sections that are still correct
- replace only the sections whose names, duties, data model, or order are wrong
- propagate every affected reference in the same pass

Bad:
- rewriting the whole spec package because one layer changed
- creating a new parallel terminology set beside the old one
- changing a design term in one section but leaving the old term in links, examples, or neighboring specs
- calling a full redesign "incremental" after discarding the old structure

If a design change affects one concept with many references, the scope is still incremental if the concept boundary is local and every impacted reference is updated in the same pass.

## References Format

Each reference entry must answer: what did we take from this, and where does it show up?

```
## Reference Name

What it contributes: [one sentence]
Maps to: [decision name or section in the spec]
```

Do not write:
- "we were inspired by"
- "this is independent of"
- "no code was copied from"

## Section Headers

Headers should name the thing, not just label a bucket.

Bad: `## Storage`
Good: `## Storage: PostgreSQL owns state, object storage owns artifacts`

Bad: `## Retry`
Good: `## Retry policy: lease expiry triggers one reclaim path`

A header that requires reading the section to understand what it covers needs rewording.

## Default Style

- concise
- technical
- explicit
- low-fluff
- human-readable before agent-readable

Prefer tables over prose for contracts.
Prefer Mermaid diagrams over prose for flows in HTML output. Prefer ASCII only for legacy Markdown fallback.
Prefer direct rules over explanatory paragraphs.
