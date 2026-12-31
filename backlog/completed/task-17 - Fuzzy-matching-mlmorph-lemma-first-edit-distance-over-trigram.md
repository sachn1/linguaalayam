---
id: TASK-17
title: 'Fuzzy matching: mlmorph lemma first, edit distance over trigram'
status: Done
assignee:
  - '@sachn1'
created_date: '2026-10-12T12:00:00Z'
labels:
  - search
  - language
milestone: m-5
dependencies: []
references:
  - https://github.com/sachn1/linguaalayam/releases/tag/v2.13.0
type: feature
ordinal: 17000
workflow_history:
  - at: '2026-10-12T12:00:00Z'
    status: Done
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Shipped in v2.13.0. Backfilled from docs/roadmap.md.
<!-- SECTION:DESCRIPTION:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
- **mlmorph lemma tried before fuzzy matching, for every caller** — `DictionaryTools.fuzzy_lookup()` now runs the existing lemma-lookup step internally (previously wired into `web.py`'s search only); the MCP tools, REST `/lookup/fuzzy`, the CLI RAG pipeline, the eval harness, and the debug script all get it automatically with no call-site changes. Fixes real inflected-form queries (e.g. എഴുതുന്നു → എഴുതുക) that neither trigram nor edit distance alone could retrieve
- **Fuzzy fallback switched from pg_trgm trigram similarity to normalized Levenshtein edit distance** — trigram's similarity ratio structurally penalizes short words (a fixed-size typo costs a much bigger fraction of a short word's trigram set), silently hiding real typos below the confidence bar; edit distance doesn't have this bias. Confirmed empirically against the real corpus (precision/recall/F1/AUC analysis across English and Malayalam) before switching, not assumed
- **Thresholds recalibrated for the new metric, not carried over from pg_trgm** — the retrieval-time gate (`fuzzy_lookup`'s own `threshold`) moved `0.3` → `0.75`; the display-confidence gate (`_MIN_CONFIDENT_SCORE`/`MIN_SCORE`) moved `0.55` → `0.80`. At the old `0.55`, edit distance's own precision is only ~0.51 — carrying the number over uncalibrated would have been worse than keeping trigram
- **Embeddings ruled out as a secondary semantic check** — tested twice against the real corpus (a single-pair test, then a proper candidate-list test with pairwise word-to-word comparison); genuinely unrelated real words scored 0.65–0.92 semantic similarity against each other, no usable separation from "same word" (1.0). Not pursued further
<!-- SECTION:FINAL_SUMMARY:END -->
