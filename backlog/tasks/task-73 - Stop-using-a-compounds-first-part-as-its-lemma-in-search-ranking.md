---
id: TASK-73
title: Stop using a compound's first part as its lemma in search ranking
status: Proposed
assignee: []
created_date: '2026-12-31T14:59:04Z'
updated_date: '2026-12-31T23:27:33Z'
field_updated_at:
  content: '2026-12-31T23:27:33.481Z'
labels:
  - search
  - language
milestone: m-7
dependencies:
  - TASK-22
type: bug
ordinal: 73000
workflow_history:
  - at: '2026-12-31T14:59:06Z'
    status: Proposed
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
get_lemma returns the first stem of mlmorph's best analysis even for compounds, e.g. അസൂക്ഷ്മം gives അ, നയനൗഷധം gives നയനം, പരിവർത്തി gives പരി. Applying the same single-stem filter used for labels would change the lemma for 818 of 5,967 analysed headwords in a sample (811 become none; many are harmless self-lemmas). It changes search ranking, so measure it with the evals before shipping.

Source: investigation during PR #55.
Under the one-stem-versus-more rule a compound has no inflectional lemma, so the likely answer is that get_lemma returns nothing for multi-part analyses; a compound's first part is a splitter fact.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Effect on lemma-first ranking measured on the eval set
- [ ] #2 Decision recorded: filter, keep, or verify roots against the dictionary
<!-- AC:END -->
