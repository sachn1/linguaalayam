---
id: TASK-22
title: Stop rewriting chillu letters before mlmorph analysis
status: Done
assignee:
  - '@sachn1'
created_date: '2026-12-30T18:00:43Z'
updated_date: '2026-12-31T22:43:34Z'
field_updated_at:
  content: '2026-12-31T22:43:32.416Z'
  status: '2026-12-31T22:43:34.608Z'
labels:
  - language
milestone: m-6
dependencies: []
references:
  - https://github.com/sachn1/linguaalayam/pull/55
  - 'branch: bugfix/mlmorph-chillu-analysis'
type: bug
ordinal: 22000
workflow_history:
  - at: '2026-12-30T18:00:46Z'
    status: In Progress
  - at: '2026-12-31T22:43:31Z'
    checked: {ac: [1]}
  - at: '2026-12-31T22:43:31Z'
    checked: {ac: [2]}
  - at: '2026-12-31T22:43:32Z'
    checked: {ac: [3]}
  - at: '2026-12-31T22:43:34Z'
    from: In Progress
    status: Done
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The wrapper rewrote atomic chillus before calling mlmorph, so words ending in ൻ were read as datives (923 of 1,323 sampled) and lemmas never matched headword spelling.

Source: investigation Dec 2026. PR open, CI green.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 PR merged and deployed
- [x] #2 In production, `അവൻ` and `രാമൻ` show no dative label
- [x] #3 Production database checked for stored dative labels (see the stored-labels task)
<!-- AC:END -->
