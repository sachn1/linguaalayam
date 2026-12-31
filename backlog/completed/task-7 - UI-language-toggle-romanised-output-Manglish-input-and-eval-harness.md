---
id: TASK-7
title: UI language toggle, romanised output, Manglish input and eval harness
status: Done
assignee:
  - '@sachn1'
created_date: '2026-06-02T12:00:00Z'
labels:
  - product
  - eval
  - language
milestone: m-2
dependencies: []
references:
  - https://github.com/sachn1/linguaalayam/releases/tag/v2.2.0
type: task
ordinal: 7000
workflow_history:
  - at: '2026-06-02T12:00:00Z'
    status: Done
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Shipped in v2.2.0. Backfilled from docs/roadmap.md.
<!-- SECTION:DESCRIPTION:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
- **UI language toggle** — English / Malayalam interface labels; JSON locale bundles, no page reload
- **Romanised output toggle** — Malayalam definitions returned with ISO romanisation alongside for users who cannot read the script (toggle with **A ↔ അ** button)
- **Smart multi-word search** — phrases and definition queries (multiple words in fuzzy mode) automatically route to semantic retrieval instead of fuzzy headword matching. *Superseded in v2.13.1 below ("Retire semantic fallback from web search"): removed because it wasn't found to work reliably — fuzzy/edit-distance now runs on every query instead.*
- **Manglish input (formal romanisation)** — Latin queries that miss exact/fuzzy are tried against multiple formal transliteration schemes; falls back to semantic if no match. Known limitation: informal romanisation ("oduka") is not reliably handled — resolved in v2.9.0 via Varnam.
- **Evaluation harness** — corpus-derived query sets (10 intents, EN + ML inputs, generated from live DB); offline model comparison with per-intent metrics and MLflow tracking
<!-- SECTION:FINAL_SUMMARY:END -->
