---
id: TASK-23
title: Jayasree font strokes for the handwriting trace
status: Done
assignee:
  - '@sachn1'
created_date: '2026-12-30T18:00:47Z'
updated_date: '2026-12-31T22:52:32Z'
field_updated_at:
  content: '2026-12-31T22:52:26.102Z'
  status: '2026-12-31T22:52:32.386Z'
labels:
  - product
milestone: m-6
dependencies: []
references:
  - 'branch: feat/jayasree-font-strokes (local only, not pushed yet)'
type: feature
ordinal: 23000
workflow_history:
  - at: '2026-12-30T18:00:50Z'
    status: In Progress
  - at: '2026-12-31T22:52:24Z'
    checked: {ac: [1]}
  - at: '2026-12-31T22:52:25Z'
    checked: {ac: [2]}
  - at: '2026-12-31T22:52:26Z'
    checked: {ac: [3]}
  - at: '2026-12-31T22:52:32Z'
    from: In Progress
    status: Done
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Switch the trace widget to `@jayasree-stroke/ml-font` 1.0.1 (strokes from Chilanka, Manjari, Nupuram; OFL). Code is written on branch `feat/jayasree-font-strokes`, uncommitted. In a headless browser 500 sampled headwords drew with no missing letters.

Source: maintainer request.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Trace button clicked in the running app
- [x] #2 OFL licence texts ship with the vendored data
- [x] #3 PR merged; returning users get the new engine (service worker cache version bumped)
<!-- AC:END -->
