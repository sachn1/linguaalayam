---
id: TASK-19
title: Cold-start latency fix
status: Done
assignee:
  - '@sachn1'
created_date: '2026-10-13T12:00:00Z'
labels:
  - platform
  - performance
milestone: m-5
dependencies: []
references:
  - https://github.com/sachn1/linguaalayam/releases/tag/v2.13.2
type: enhancement
ordinal: 19000
workflow_history:
  - at: '2026-10-13T12:00:00Z'
    status: Done
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Shipped in v2.13.2. Backfilled from docs/roadmap.md.
<!-- SECTION:DESCRIPTION:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
- **Lazy ML imports** — `langchain_anthropic`, `sentence-transformers`, and the cross-encoder reranker are now imported inside the functions that need them instead of at module load time, cutting cold-start import time from ~14.3s to ~7.9s locally.
- **Background-loaded embedding model** — `LazyEmbeddingService` lets the app start serving `/health` and other non-search routes immediately, while the real embedding model loads in a background thread; any request that actually needs it blocks only until that load finishes, not until the next cold start. Measured on production Cloud Run: cold starts dropped from ~38.6s to ~7.9s average.
<!-- SECTION:FINAL_SUMMARY:END -->
