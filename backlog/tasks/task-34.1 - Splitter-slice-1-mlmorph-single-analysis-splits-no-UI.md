---
id: TASK-34.1
title: 'Splitter slice 1: mlmorph single-analysis splits, no UI'
status: Proposed
assignee: []
created_date: '2026-12-31T21:00:55Z'
updated_date: '2026-12-31T23:27:24Z'
field_updated_at:
  content: '2026-12-31T23:27:24.386Z'
labels:
  - language
milestone: m-7
dependencies:
  - TASK-33
parent_task_id: TASK-34
type: feature
ordinal: 74000
workflow_history:
  - at: '2026-12-31T21:00:57Z'
    status: Proposed
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
A separate split_word() function (not analyse_word) returning the parts, the inflection tags and the source. It returns a split only when mlmorph gives exactly one analysis for the word; when several analyses compete it returns nothing. Candidate refinements to calibrate on the gold set: exclude particle and suffix analyses that are not compounds (എന്നാൽ + ഉം, അലമ്പ് + അൽ), exclude the demonstrative prefix junk (ഇ<dem>അടി). No page changes in this slice.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 split_word() lives apart from analyse_word and is unit-tested with pinned mlmorph outputs: positives ആൽത്തറയിൽ and മഴക്കാലം; negatives കാലജ്ഞൻ (competing analyses), എന്നാലും, ഇടി
- [ ] #2 Precision against the gold set measured and written in docs/morphology.md
- [ ] #3 Rule conditions chosen from the maintainer's review, not guessed
<!-- AC:END -->
