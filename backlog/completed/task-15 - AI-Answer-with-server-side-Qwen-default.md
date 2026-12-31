---
id: TASK-15
title: AI Answer with server-side Qwen default
status: Done
assignee:
  - '@sachn1'
created_date: '2026-09-13T12:00:00Z'
labels:
  - agentic
  - product
milestone: m-5
dependencies: []
references:
  - https://github.com/sachn1/linguaalayam/releases/tag/v2.11.0
type: feature
ordinal: 15000
workflow_history:
  - at: '2026-09-13T12:00:00Z'
    status: Done
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Shipped in v2.11.0. Backfilled from docs/roadmap.md.
<!-- SECTION:DESCRIPTION:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
- **AI Answer toggle** — cost-aware nudging and sidebar settings in the web UI; TogetherAI (Qwen 3.5 9B) added as the web app's free server-side default, alongside bring-your-own-key Anthropic/OpenAI; adapter internals deduped into a shared `LangChainAdapter` base
- **Smarter query-understanding fallback** — regex patterns still tried first; LLM fallback improved for phrasings the patterns miss
- **Marian translation guard** — translation is no longer applied against a stale input-language flag, guarded via `langdetect`
- **Analytics dashboard rework** — per-query country/client/timestamp breakdowns, restricted to real search traffic
<!-- SECTION:FINAL_SUMMARY:END -->
