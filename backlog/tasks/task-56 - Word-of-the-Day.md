---
id: TASK-56
title: Word of the Day
status: Proposed
assignee: []
created_date: '2026-12-30T18:02:56Z'
updated_date: '2026-12-31T23:27:42Z'
field_updated_at:
  content: '2026-12-31T23:27:42.208Z'
labels:
  - product
dependencies: []
type: feature
ordinal: 56000
workflow_history:
  - at: '2026-12-30T18:02:59Z'
    status: Proposed
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Daily featured word, frequency-filtered (top 5k excluded), alternating English and Malayalam. Preference (EN only, ML only, alternate) in localStorage. Opt-in Android push via service worker.

Source: roadmap Next.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Daily word chosen deterministically; frequency list sourced
- [ ] #2 Preference setting persists
- [ ] #3 Push is opt-in and works in the TWA
<!-- AC:END -->
