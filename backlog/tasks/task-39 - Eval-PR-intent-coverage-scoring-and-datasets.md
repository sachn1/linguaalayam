---
id: TASK-39
title: 'Eval PR: intent coverage, scoring and datasets'
status: Done
assignee:
  - '@sachn1'
created_date: '2026-12-30T18:01:49Z'
updated_date: '2026-12-31T23:02:36Z'
field_updated_at:
  status: '2026-12-31T23:02:36.384Z'
  assignee: '2026-12-31T14:41:08.194Z'
  content: '2026-12-31T23:02:29.322Z'
labels:
  - eval
milestone: m-6
dependencies:
  - TASK-38
references:
  - https://github.com/sachn1/linguaalayam/pull/59
  - 'branch: feature/eval-intent-coverage'
type: chore
ordinal: 39000
workflow_history:
  - at: '2026-12-30T18:01:51Z'
    status: Proposed
  - at: '2026-12-31T14:41:08Z'
    from: Proposed
    status: In Progress
  - at: '2026-12-31T23:02:27Z'
    checked: {ac: [2]}
  - at: '2026-12-31T23:02:28Z'
    checked: {ac: [1]}
  - at: '2026-12-31T23:02:29Z'
    checked: {ac: [3]}
  - at: '2026-12-31T23:02:36Z'
    from: In Progress
    status: Done
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
`eval/expand-intent-coverage` holds uncommitted search fixes (homograph numbers, normalisation) and eval data and scoring. Split into a search-fixes PR and an eval PR. Remote branch has diverged.

Source: eval branch note.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Search-fixes PR merged
- [x] #2 Eval data and scoring PR merged
- [x] #3 Local database and code in step again
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Rollout step 5. Depends on the headword columns for homograph-aware scoring.
<!-- SECTION:NOTES:END -->
