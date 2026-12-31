---
id: TASK-24
title: Rerun retrieval evals on the full database
status: Proposed
assignee: []
created_date: '2026-12-30T18:00:51Z'
updated_date: '2026-12-31T23:09:00Z'
field_updated_at:
  content: '2026-12-31T23:09:00.368Z'
labels:
  - eval
  - search
milestone: m-7
dependencies:
  - TASK-39
  - TASK-40
type: spike
ordinal: 24000
workflow_history:
  - at: '2026-12-30T18:00:54Z'
    status: Proposed
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The 27 Oct embedding comparison searched a 5,097-entry sample that contains every expected answer, against about 214,000 real entries, so scores are optimistic.

Source: eval review Dec 2026.
Overlaps: Production embedding upgrade (this is its prerequisite).
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 mpnet and LaBSE evaluated against the whole database
- [ ] #2 Per-intent Hit@1 and Hit@5 with confidence intervals recorded
- [ ] #3 Memory use and load time of each model measured
<!-- AC:END -->
