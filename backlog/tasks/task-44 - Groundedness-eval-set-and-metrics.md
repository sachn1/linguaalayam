---
id: TASK-44
title: Groundedness eval set and metrics
status: Proposed
assignee: []
created_date: '2026-12-30T18:02:08Z'
updated_date: '2026-12-31T23:08:42Z'
field_updated_at:
  content: '2026-12-31T23:08:42.888Z'
labels:
  - eval
  - agentic
milestone: m-8
dependencies: []
type: task
ordinal: 44000
workflow_history:
  - at: '2026-12-30T18:02:11Z'
    status: Proposed
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
30-40 hand-checked phrases (Malayalam, Manglish, English) including ഇരിക്കുക and അസുര and queries with no dictionary support. Metrics: citation validity, grounded rate, correct abstention, answer faithfulness, with bootstrap CIs in MLflow.

Source: docs/ai_groundedness_plan.md (branch `feature/ai-groundedness`).
Overlaps: Offline and online evals; LLM judge.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Set reviewed by a Malayalam speaker
- [ ] #2 Baseline on the current Qwen prompt recorded
<!-- AC:END -->
