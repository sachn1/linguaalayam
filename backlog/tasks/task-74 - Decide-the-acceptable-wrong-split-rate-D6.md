---
id: TASK-74
title: Decide the acceptable wrong-split rate (D6)
status: Proposed
assignee: []
created_date: '2026-12-31T21:01:24Z'
updated_date: '2026-12-31T23:27:30Z'
field_updated_at:
  content: '2026-12-31T23:27:30.457Z'
labels:
  - language
  - eval
milestone: m-7
dependencies:
  - TASK-33
type: spike
ordinal: 75000
workflow_history:
  - at: '2026-12-31T21:01:26Z'
    status: Proposed
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
How many shown splits may be wrong before the 'Built from' line is switched on? For a learner audience the starting proposal is near zero tolerance, for example at least 95% right on the verified gold set, with unverified splits never shown. The number can only be chosen once the gold set gives a measured precision for the single-analysis rule. Record the outcome as a decision on the board.

Source: maintainer discussion; plan decision D6.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Gold-set precision of the single-analysis rule known
- [ ] #2 Threshold chosen by the maintainer and recorded as a decision
<!-- AC:END -->
