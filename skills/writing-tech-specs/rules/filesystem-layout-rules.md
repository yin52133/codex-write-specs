# Filesystem Layout Rules

Use this when the change introduces or modifies:
- top-level tool or package boundaries
- a feature-local directory such as `docs/<feature>/` or `tools/<tool>/`
- output bundles or run-scoped result directories
- ownership boundaries between code, config, design docs, tests, and generated artifacts

## Core Rule

When filesystem layout matters, document two things together:
- a tree or prefix layout relative to a stable root
- an ownership table explaining what each path is responsible for

Tree without ownership is ambiguous.
Ownership without tree is hard to scan.

## Minimum Layout Contract

### 1. Relevant Tree

First declare the root you are describing. Pick the narrowest stable root that matches the change.

Common roots:
- repository root
- feature or tool root
- output root such as `output/<run_id>/`
- mounted path such as `/mnt/pipeline/results/...`
- deployment path such as `/var/app/releases/...`
- storage prefix such as `s3://bucket/prefix/...`

Then show the changed subtree or prefix layout under that root.
Do not dump the whole repository or the whole bucket.

Repo-local example:

```text
Root: repository root

tools/example/
├── main.py
├── config.py
├── config/
├── design/
├── src/
├── test/
└── output/
```

External-output example:

```text
Root: s3://analytics-bucket/fund-caps/<run_id>/

cache/
table/
report.html
manifest.json
```

### 2. Ownership Rules

Add a compact table. Paths may be written relative to the declared root when that is clearer.

| Path | Responsibility |
|------|----------------|
| `main.py` | default entrypoint and CLI |
| `config.py` | config contract and defaults |
| `src/` | executable implementation |
| `design/` | canonical design docs and references |
| `test/` | unit and integration coverage |
| `output/<run_id>/` | run-scoped generated artifacts |
| `s3://bucket/prefix/<run_id>/table/` | exported user-facing tables |

### 3. Output Layout

If the tool writes files, declare the result layout explicitly.

Typical questions to answer:
- what is the root output path pattern
- which paths are machine-readable
- which paths are user-facing
- which paths are disposable caches versus required deliverables
- whether output is run-scoped, date-scoped, or global

Example:

```text
Root: output/<run_id>/

cache/
table/
report.html
```

For repo-external outputs, use the same pattern with the external root:

```text
Root: /mnt/pipeline/results/<run_id>/

cache/
table/
report.html
```

### 4. Untouched Leaves

If the change intentionally leaves surrounding directories alone, say so directly.

Example:
- `core/` remains unchanged
- `signals/` remains unchanged
- existing non-feature tools remain unchanged

## Good Patterns

Good:
- one feature-local subtree with clear ownership boundaries
- one run-scoped output root for generated artifacts
- one explicit external root when outputs live outside the repository
- one canonical design-doc location for the feature
- one short list of unchanged neighboring paths when boundary clarity matters

Bad:
- fake repo-relative paths for outputs that actually live in S3, mounted volumes, or deployment paths
- mixing source code, generated outputs, and manual docs in one directory without explanation
- inventing a new top-level directory without saying why it exists
- listing directories without saying which one is canonical
- copying the whole repo tree when only one subtree changed

## When to Split Into `filesystem-layout.html`

Use a companion `filesystem-layout.html` when:
- the layout is central to the design
- the main spec would become noisy if it included the full tree
- the output bundle has enough detail to need its own contract
- ownership boundaries are part of the risk or review surface

Otherwise, a short subsection inside the main spec is enough.
Use `filesystem-layout.md` only when the package is intentionally using legacy Markdown fallback.
