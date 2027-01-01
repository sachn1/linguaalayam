---
id: TASK-32
title: Performance and cost audit
status: Proposed
assignee: []
created_date: '2026-12-30T18:01:22Z'
updated_date: '2026-12-31T23:27:41Z'
field_updated_at:
  content: '2026-12-31T23:27:41.248Z'
labels:
  - platform
  - search
  - performance
milestone: m-10
dependencies:
  - TASK-25
type: enhancement
ordinal: 32000
workflow_history:
  - at: '2026-12-30T18:01:25Z'
    status: Proposed
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Find where time and money actually go, then pull only the levers that pay off. Covers web search latency (the old slow multi-word concern may already be fixed since semantic left the web path in v2.13.1), cold start, query caching, int8 quantisation of the embedding model (`quantise=true` exists, not enabled on GCP), and Docker image and build speed including moving Poetry to uv (mind the CPU/GPU torch override).

Source: roadmap Backlog; GCP deployment notes; maintainer ideas.
Overlaps: Hosting cost decision (cost numbers feed this); Production embedding upgrade (re-measure int8 after the model decision).
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Per-request timings taken on production and where the time goes written down
- [ ] #2 Query cache decided on measured hit rate; invalidated when the corpus changes
- [ ] #3 int8 quality and memory measured before and after
- [ ] #4 Docker build time and image size measured; Poetry to uv evaluated, CPU/GPU torch handling kept working
- [ ] #5 Each lever adopted or dropped with a reason
<!-- AC:END -->
