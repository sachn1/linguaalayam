---
id: TASK-25
title: Production embedding upgrade
status: Proposed
assignee: []
created_date: '2026-12-30T18:00:55Z'
updated_date: '2026-12-31T23:09:01Z'
field_updated_at:
  content: '2026-12-31T23:09:01.655Z'
labels:
  - search
milestone: m-7
dependencies:
  - TASK-24
type: spike
ordinal: 25000
workflow_history:
  - at: '2026-12-30T18:01:08Z'
    status: Proposed
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
On Malayalam definition queries LaBSE scored Hit@5 0.86 vs mpnet 0.62, and 0.67 vs 0.28 on descriptions with no shared words, but it is weaker on English descriptions (0.64 vs 0.81). Switching means re-embedding about 214,000 entries (~2h CPU).

Source: roadmap Backlog; eval results 27 Oct 2026.
Overlaps: Embedding fine-tuning research; int8 quantisation; ml_from_ml_semantic quality (merged here).
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Decision recorded with the full-database eval results
- [ ] #2 If switching: re-ingest, Cloud Run memory and cold start measured
- [ ] #3 ml_from_ml_semantic Hit@1 (was 20%) rechecked
<!-- AC:END -->
