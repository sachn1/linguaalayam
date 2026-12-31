---
id: TASK-26
title: 'Retrieval improvement study: recall, hybrid BM25 + RRF, reranking'
status: Proposed
assignee: []
created_date: '2026-12-30T18:00:59Z'
updated_date: '2026-12-31T23:09:03Z'
field_updated_at:
  content: '2026-12-31T23:09:03.142Z'
labels:
  - search
  - eval
milestone: m-7
dependencies:
  - TASK-24
type: spike
ordinal: 26000
workflow_history:
  - at: '2026-12-30T18:01:01Z'
    status: Proposed
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Recall is the bottleneck (an earlier run found 40/50 English and 34/46 Malayalam queries missing from all three tools), so ranking alone cannot help. Study: (1) per-tool miss breakdown by intent; (2) BM25 or Postgres full-text on definition text fused with embeddings by reciprocal rank fusion (no Malayalam stemming in Postgres, so start with `simple` tokenising or pg_trgm); (3) multi-query expansion for the MCP and agent path only; (4) rerankers, including a hosted multilingual one such as Cohere (check Malayalam quality and the privacy and cost of sending queries out).

Prior evidence: RRF merging made zero difference on the 96-query set and the mmarco cross-encoder made results worse, so measure on the full database first.
Source: research notes; maintainer ideas.
Overlaps: Full-database evals (prerequisite); Production embedding upgrade.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Per-tool miss breakdown by intent recorded
- [ ] #2 Hybrid BM25 + RRF compared against embeddings-only on the full-database eval
- [ ] #3 Multi-query and at least one hosted reranker tried, with cost and latency
- [ ] #4 Decision recorded: adopt, drop, or park each
<!-- AC:END -->
