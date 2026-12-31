---
id: TASK-18
title: Retire semantic fallback from web search
status: Done
assignee:
  - '@sachn1'
created_date: '2026-10-13T12:00:00Z'
labels:
  - search
  - performance
milestone: m-5
dependencies: []
references:
  - https://github.com/sachn1/linguaalayam/releases/tag/v2.13.1
type: chore
ordinal: 18000
workflow_history:
  - at: '2026-10-13T12:00:00Z'
    status: Done
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Shipped in v2.13.1. Backfilled from docs/roadmap.md.
<!-- SECTION:DESCRIPTION:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
- **`semantic_lookup` removed from the web search path** — the web UI's `/search` route now always runs fuzzy (edit-distance) lookup regardless of word count, and never falls back to semantic/HNSW retrieval. It wasn't found to work reliably for meaning-based queries in practice. This supersedes v2.2.0's "Smart multi-word search" and the "automatic semantic fallback" part of v2.9.0's "Search mode removed" entry above — both are now inaccurate as written. `semantic_lookup` itself is unchanged and still live via MCP, the REST `/lookup/semantic` endpoint, the CLI RAG pipeline, and the eval harness — only the web UI stopped calling it.
- **AI hint split into two honest variants** — "empty" (nothing confident found at all) vs. "weak" (something shown but may not be what was meant), instead of one generic nudge regardless of which case applies.
<!-- SECTION:FINAL_SUMMARY:END -->
