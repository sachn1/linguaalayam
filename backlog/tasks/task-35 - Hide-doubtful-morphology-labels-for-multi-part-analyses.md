---
id: TASK-35
title: Hide doubtful morphology labels for multi-part analyses
status: Done
assignee:
  - '@sachn1'
created_date: '2026-12-30T18:01:34Z'
updated_date: '2026-12-31T22:43:01Z'
field_updated_at:
  status: '2026-12-31T22:43:01.866Z'
  assignee: '2026-12-31T14:59:02.989Z'
  content: '2026-12-31T22:42:58.713Z'
labels:
  - language
milestone: m-6
dependencies:
  - TASK-22
references:
  - https://github.com/sachn1/linguaalayam/pull/55
type: bug
ordinal: 35000
workflow_history:
  - at: '2026-12-30T18:01:36Z'
    status: Proposed
  - at: '2026-12-31T14:59:02Z'
    from: Proposed
    status: In Progress
  - at: '2026-12-31T22:42:58Z'
    checked: {ac: [1]}
  - at: '2026-12-31T22:42:58Z'
    checked: {ac: [2]}
  - at: '2026-12-31T22:43:01Z'
    from: In Progress
    status: Done
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Until the splitter and judge exist, stop showing `related to X` for words mlmorph splits into several parts. Loses some correct labels (മഴ + കാലം).

Source: plan decision.
Implemented in PR #55; the written rules and limits are in docs/morphology.md. Multi-part analyses are handled by the splitter parent task.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 No unverified compound analysis on screen
- [x] #2 Single-root labels unchanged
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Implemented in PR #55 together with the chillu fix: only single-stem analyses with a known part of speech are labelled.
<!-- SECTION:NOTES:END -->
