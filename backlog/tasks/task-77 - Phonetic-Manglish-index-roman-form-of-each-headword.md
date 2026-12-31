---
id: TASK-77
title: 'Phonetic Manglish index: roman form of each headword'
status: Proposed
assignee: []
created_date: '2026-12-31T23:53:52Z'
labels:
  - search
  - language
milestone: m-7
dependencies:
  - TASK-38
type: feature
ordinal: 82000
workflow_history:
  - at: '2026-12-31T23:53:55Z'
    status: Proposed
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
From the old roadmap: store the ml2en romanisation of each Malayalam headword (a headword_roman value) so Manglish queries can be matched by edit distance against it. TASK-38 was marked Done after the clean headword shipped (#58), but this roman part was not built. Put it in the headword_lookup side table, not on dictionary_entries, for the same reason as decision-1.

Source: retired docs/roadmap.md.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 headword_roman added to the side table and filled at ingest
- [ ] #2 Manglish eval intents measured with and without it
<!-- AC:END -->
