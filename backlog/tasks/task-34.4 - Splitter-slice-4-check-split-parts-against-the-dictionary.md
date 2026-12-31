---
id: TASK-34.4
title: 'Splitter slice 4: check split parts against the dictionary'
status: Proposed
assignee: []
created_date: '2026-12-31T21:01:32Z'
updated_date: '2026-12-31T23:27:27Z'
field_updated_at:
  content: '2026-12-31T23:27:27.337Z'
labels:
  - language
milestone: m-7
dependencies:
  - TASK-34.1
  - TASK-38
parent_task_id: TASK-34
type: enhancement
ordinal: 78000
workflow_history:
  - at: '2026-12-31T21:01:35Z'
    status: Proposed
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Verify that each part of a split is a headword (using the clean headword column, so numbered homographs match) or a known affix or particle. In a sample of 8,000 headwords, about 93% of single mlmorph splits already had every part as a headword, so this slice removes a few more wrong ones and mainly guards the later tiers (rules, LLM).
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Part check uses headword_clean
- [ ] #2 Known affixes and particles listed with a source
- [ ] #3 Effect on gold-set precision measured
<!-- AC:END -->
