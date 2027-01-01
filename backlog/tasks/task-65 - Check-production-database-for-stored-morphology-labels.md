---
id: TASK-65
title: Check production database for stored morphology labels
status: Proposed
assignee: []
created_date: '2026-12-30T18:03:31Z'
updated_date: '2026-12-31T23:27:32Z'
field_updated_at:
  content: '2026-12-31T23:27:32.459Z'
labels:
  - platform
  - language
milestone: m-7
dependencies:
  - TASK-22
type: bug
ordinal: 65000
workflow_history:
  - at: '2026-12-30T18:03:34Z'
    status: Proposed
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Local rows carry no stored labels; production's database was not checked. If it has dative labels from the chillu bug, backfill.

Source: investigation Dec 2026.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Production count of dative labels known
- [ ] #2 Backfill done if non-zero
<!-- AC:END -->
