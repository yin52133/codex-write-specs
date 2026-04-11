# Diagram Rules

## When to Draw

ASCII diagrams are required when flow or structure matters.

Use ASCII for:
- startup sequence
- call order between modules
- layer ordering
- state transitions
- cross-system write order

## When Not to Draw

Do not use a diagram for:
- listing what a module does (use a table)
- explaining a concept (use prose)
- decorating a section that would be clearer as a list

A diagram that is just labeled boxes with no arrows shows nothing.

## Requirements

Every diagram must:
- show call direction with arrows (`──►`)
- show order top-to-bottom or left-to-right
- label each arrow or box with a name a human can read immediately
- show the failure branch if behavior differs from the success path

## Format

```
session start
      │
      ▼
memfold load --mode normal --intent startup
      │
      ├── reads boot/bundle.md
      │         │
      │         └── file missing? → return degraded=true, items=[]
      │
      ▼
returns { items: [...], total_tokens: 128, degraded: false }
      │
      ▼
host injects items[].text into system prompt
```

## Mermaid

Do not default to Mermaid. Only use it if the user explicitly asks.
