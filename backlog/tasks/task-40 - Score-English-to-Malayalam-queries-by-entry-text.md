---
id: TASK-40
title: Eval harness fixes and coverage
status: Proposed
assignee: []
created_date: '2026-12-30T18:01:53Z'
updated_date: '2026-12-31T23:09:07Z'
field_updated_at:
  content: '2026-12-31T23:09:07.354Z'
labels:
  - eval
milestone: m-7
dependencies: []
type: task
ordinal: 40000
workflow_history:
  - at: '2026-12-30T18:01:56Z'
    status: Proposed
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Make the eval numbers trustworthy and cheap to rerun. (1) English-to-Malayalam queries scored by entry text: the scorer expects the Malayalam headword but search returns the English entry (mpnet 84%, LaBSE 76-86% by entry text vs 4-20% as scored). (2) Only one should-find-nothing query per language; 27 polysemous queries are not in the runs; inflected queries are generated and resolved by mlmorph (circular). (3) A full run takes ~50 minutes, mostly Varnam calls: cache them on disk and compute exact and fuzzy once per query.

Source: eval review Dec 2026; eval branch note.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Scorer counts entry-text matches; English-input totals recomputed
- [ ] #2 At least 30 negative queries per language
- [ ] #3 Polysemous set included in runs; inflection queries hand-written
- [ ] #4 Rerun time under 15 minutes; Varnam cache invalidates when Varnam changes
<!-- AC:END -->
