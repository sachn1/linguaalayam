---
id: TASK-52
title: 'Observability: LLM tracing and production monitoring'
status: Proposed
assignee: []
created_date: '2026-12-30T18:02:41Z'
updated_date: '2026-12-31T23:27:36Z'
field_updated_at:
  content: '2026-12-31T23:27:36.433Z'
labels:
  - platform
  - agentic
milestone: m-8
dependencies: []
type: feature
ordinal: 52000
workflow_history:
  - at: '2026-12-30T18:02:43Z'
    status: Proposed
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Per-call tokens, cost, latency and tool use for LLM calls, plus retrieval latency and top-k quality in production. Dashboard or alerts.

Source: plan; roadmap Backlog.
Overlaps: Pub/Sub and BigQuery analytics.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Cost per question visible; slow calls identifiable
- [ ] #2 Dashboard or alerts defined for production latency and quality
<!-- AC:END -->
