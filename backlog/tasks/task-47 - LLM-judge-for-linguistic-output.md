---
id: TASK-47
title: LLM judge and eval framework for linguistic output
status: Proposed
assignee: []
created_date: '2026-12-30T18:02:21Z'
updated_date: '2026-12-31T23:08:40Z'
field_updated_at:
  content: '2026-12-31T23:08:40.175Z'
labels:
  - agentic
  - language
  - eval
milestone: m-8
dependencies:
  - TASK-33
type: feature
ordinal: 47000
workflow_history:
  - at: '2026-12-30T18:02:24Z'
    status: Proposed
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Rule checks first, then a judge model stronger than the model it checks; if either fails, show nothing. Score the judge on verified sets before trusting it and cache verdicts per item. The same judge powers the evals: offline (fixed verified sets scored before release) and online (a sample of real traffic scored afterwards, plus rejection rate, "not sure" rate and feedback).

Source: maintainer requirement (wrong output is unacceptable for learners).
Overlaps: Groundedness eval set; Sandhi splitter.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Judge scored on verified examples before use
- [ ] #2 Rejections logged
- [ ] #3 Offline suite runs in CI or on demand
- [ ] #4 Sampled online scoring with a privacy-reviewed log
<!-- AC:END -->
