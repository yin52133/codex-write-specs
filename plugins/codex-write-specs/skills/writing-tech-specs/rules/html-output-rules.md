# HTML Output Rules

Use HTML as the default format for new design specs unless the repository already has a canonical Markdown-only spec set or the user explicitly requests Markdown.

Markdown is the legacy fallback. Keep Markdown only when:
- the existing canonical docs are already Markdown and the task is an incremental update
- the target review system cannot render local HTML
- the user explicitly asks for Markdown
- a downstream tool consumes Markdown and changing that contract is out of scope

Do not create both HTML and Markdown versions of the same design by default. If both are required, declare which one is canonical and which one is generated or legacy.

## Default HTML Package

When no repository convention exists, use this package:

```text
design/
├── index.html
├── modules/
│   ├── runtime-flow.html
│   ├── data-contracts.html
│   └── rollout.html
└── checklist.json
```

`index.html` is the canonical entry point. It contains:
- problem and goal
- scope and non-goals
- system boundary map
- core decisions
- links to each module page
- acceptance summary
- implementation phase summary

`modules/*.html` pages carry detailed submodule design. Split by implementation boundary, runtime flow, data contract, storage model, deployment phase, or integration point. Each module page should be useful on its own and linked from `index.html`.

`checklist.json` remains the execution tracker when tracking is part of the deliverable. Do not convert the checklist to HTML just because the design docs are HTML.

Optional companion files:
- `references.html` when external references or source mappings are material
- `changes.html` when the repo has no existing revision log and revision history is part of the deliverable
- `assets/` when the package vendors Mermaid or shared CSS locally

## HTML Document Requirements

Every HTML design document must include:
- a meaningful `<title>`
- one `<h1>` matching the document purpose
- stable `id` anchors for sections linked from `index.html`
- a navigation block back to `index.html` and to sibling module pages
- tables for contracts and ownership maps
- Mermaid blocks for diagrams that need rendering
- a Mermaid runtime configuration when the file contains Mermaid diagrams

Keep HTML semantic and reviewable. Prefer normal headings, paragraphs, lists, tables, and `<pre class="mermaid">` blocks over generated DOM-heavy markup.

## Mermaid Runtime

If any HTML file contains Mermaid, include a rendering setup in that file or in a shared local asset loaded by that file.

CDN example:

```html
<script type="module">
  import mermaid from "https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.esm.min.mjs";

  mermaid.initialize({
    startOnLoad: true,
    securityLevel: "strict",
    theme: "default"
  });
</script>
```

Vendored example:

```html
<script type="module">
  import mermaid from "./assets/mermaid.esm.min.mjs";

  mermaid.initialize({
    startOnLoad: true,
    securityLevel: "strict",
    theme: "default"
  });
</script>
```

Use a repo-local vendored path when the design must render offline or when the repository disallows CDN dependencies. Do not leave Mermaid as inert code blocks in HTML output.

## Checklist JSON

When a checklist is required, write `checklist.json` as structured data:

```json
{
  "version": 1,
  "source": "design/index.html",
  "items": [
    {
      "id": "runtime-flow-001",
      "title": "Implement deterministic retry handoff",
      "status": "pending",
      "spec_anchor": "modules/runtime-flow.html#retry-handoff",
      "spec_delta": true,
      "done_when": "duplicate reclaim count stays 0 across the recovery test matrix"
    }
  ]
}
```

Required item fields:
- `id`
- `title`
- `status`
- `spec_anchor`
- `done_when`

Use `spec_delta` when the spec has changed and implementation has not caught up yet. Clear it when implementation lands.
