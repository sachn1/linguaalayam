---
id: TASK-20
title: Phrase decomposition and citation-grounded AI Answer
status: Done
assignee:
  - '@sachn1'
created_date: '2026-10-19T12:00:00Z'
labels:
  - agentic
  - language
milestone: m-5
dependencies: []
references:
  - https://github.com/sachn1/linguaalayam/releases/tag/v2.15.0
type: feature
ordinal: 20000
workflow_history:
  - at: '2026-10-19T12:00:00Z'
    status: Done
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Shipped in v2.14.0 to v2.15.0. Backfilled from docs/roadmap.md.
<!-- SECTION:DESCRIPTION:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
- **Per-word decomposition fallback** — when a whole-phrase lookup finds nothing confident, each word is looked up individually (fuzzy + Varnam fallback) and fed to the LLM to stitch into a compositional answer, instead of giving up (e.g. Manglish "Dayavayi Irikkoo sahodara" → "please sit, brother")
- **`?debug=1` trace panel** — shows per-word Varnam candidates, what the dictionary returned, and the exact prompt sent to the LLM, for developer debugging
- Citation grounding: AI Answer quotes are checked against the real dictionary text of the cited headword (v2.15.0)
- Modular `api/web/` package replaces the single `web.py`
<!-- SECTION:FINAL_SUMMARY:END -->
