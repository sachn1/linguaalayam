---
id: TASK-38
title: 'Headword columns: clean headword and roman form'
status: Done
assignee:
  - '@sachn1'
created_date: '2026-12-30T18:01:45Z'
updated_date: '2026-12-31T22:42:49Z'
field_updated_at:
  status: '2026-12-31T22:42:49.400Z'
  assignee: '2026-12-31T14:41:05.018Z'
  content: '2026-12-31T22:42:44.886Z'
labels:
  - language
  - search
  - data
milestone: m-6
dependencies:
  - TASK-71
references:
  - https://github.com/sachn1/linguaalayam/pull/58
  - 'branch: feature/clean-headword-column'
type: feature
ordinal: 38000
workflow_history:
  - at: '2026-12-30T18:01:58Z'
    status: Proposed
  - at: '2026-12-31T14:41:05Z'
    from: Proposed
    status: In Progress
  - at: '2026-12-31T22:42:40Z'
    checked: {ac: [1]}
  - at: '2026-12-31T22:42:41Z'
    checked: {ac: [2]}
  - at: '2026-12-31T22:42:42Z'
    checked: {ac: [3]}
  - at: '2026-12-31T22:42:44Z'
    checked: {ac: [4]}
  - at: '2026-12-31T22:42:49Z'
    from: In Progress
    status: Done
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Datuk, Ekkurup and Olam number homographs (6,927, 542 and 33 entries). Add a clean headword column filled at ingest (lowercase, Malayalam-normalised, number stripped) with a Python backfill, replacing the uncommitted generated-column migration. In the same migration add `headword_roman` (ml2en output) so informal Manglish like `oduka` can fuzzy-match.

Source: eval branch work; maintainer preference; roadmap Next.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Columns populated at ingest and backfilled
- [x] #2 `പുഴ` finds `പുഴ1`, `പുഴ2`
- [x] #3 Old migration replaced
- [x] #4 Manglish eval intents improve or hold
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-31: the clean headword goes in a side table (headword_lookup), not a column on dictionary_entries, because the column migration took about 14 minutes on the real 214k-row table and blocks search while it runs. Rationale and alternatives are in the decision record. PR #58 is being reworked.
<!-- SECTION:NOTES:END -->
