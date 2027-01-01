---
id: TASK-21
title: Case-insensitive fuzzy search
status: Done
assignee:
  - '@sachn1'
created_date: '2026-12-30T18:00:39Z'
updated_date: '2026-12-31T22:43:25Z'
field_updated_at:
  assignee: '2026-12-30T20:45:50.974Z'
  content: '2026-12-31T22:43:22.860Z'
  status: '2026-12-31T22:43:25.676Z'
labels:
  - search
milestone: m-6
dependencies: []
references:
  - https://github.com/sachn1/linguaalayam/pull/54
  - 'branch: bugfix/case-insensitive-fuzzy'
type: bug
ordinal: 21000
workflow_history:
  - at: '2026-12-30T18:00:42Z'
    status: In Progress
  - at: '2026-12-31T22:43:22Z'
    checked: {ac: [1]}
  - at: '2026-12-31T22:43:22Z'
    checked: {ac: [2]}
  - at: '2026-12-31T22:43:25Z'
    from: In Progress
    status: Done
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Fuzzy search compared headwords case-sensitively. Olam headwords are almost all capitalised, so `cat` could not reach `Cat`.

Source: bug found in production. PR open, CI green.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 PR merged and deployed
- [x] #2 In production, searching `cat` ranks `Cat` first
<!-- AC:END -->
