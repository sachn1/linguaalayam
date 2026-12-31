---
id: TASK-13
title: Informal Manglish via Varnam, ingest-time morphology and handwriting trace
status: Done
assignee:
  - '@sachn1'
created_date: '2026-07-23T12:00:00Z'
labels:
  - language
  - product
  - search
milestone: m-4
dependencies: []
references:
  - https://github.com/sachn1/linguaalayam/releases/tag/v2.9.1
type: feature
ordinal: 13000
workflow_history:
  - at: '2026-07-23T12:00:00Z'
    status: Done
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Shipped in v2.9.0 to v2.9.1. Backfilled from docs/roadmap.md.
<!-- SECTION:DESCRIPTION:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
- **Informal Manglish via Varnam** — Latin queries that miss exact/fuzzy now try the [Varnam](https://varnamproject.com) API for informal romanisation (e.g. *oduka* → *ഓടുക*) before falling back to the local formal transliteration schemes from v2.2.0; resolves the informal-romanisation gap noted there
- **Search mode removed** — the exact/fuzzy/semantic selector is gone from both UI and `/search`; retrieval is always fuzzy-first (exact matches score 1.0). *The "automatic semantic fallback" part was itself removed later — see v2.13.1 below ("Retire semantic fallback from web search").*
- **`ml_ml` source filter** — Datuk + Sayahna merged under one "All Malayalam → Malayalam" UI option; the old `datuk`-expands-to-both behaviour is now explicit
- **Morphology computed at ingest time** — `DatukEntry`/`SayahnaEntry` store mlmorph analysis at parse time instead of recomputing it per search request
- **Clickable definitions** — ML→ML definition tokens that exist as their own headword become links, via a cached `DictionaryTools.ml_headword_set()`
- **`transliteration/` package** — `morphology.py`, `varnam.py`, and the existing romanisation helpers (`core.py`) consolidated under one package
- **Search UI simplification** — visible language dropdown removed (kept only as a hidden field driven by speech recognition / browser locale); mode selector and its help text removed
- **Handwriting trace** — [jayasree](https://github.com/sachn1/jayasree) (published to npm, formerly the malayalam-stroker repo) animates stroke-by-stroke handwriting for Malayalam headwords; trace button on Datuk/Sayahna entries, lazy-loaded client-side so the ~11.6MB glyph/stroke data is never fetched unless clicked; vendored from npm at build time via `make sync-jayasree`, no runtime CDN dependency
- **Varnam candidate validation** — suggestions are validated against real dictionary entries before being shown, instead of trusting Varnam's ranking blindly
<!-- SECTION:FINAL_SUMMARY:END -->
