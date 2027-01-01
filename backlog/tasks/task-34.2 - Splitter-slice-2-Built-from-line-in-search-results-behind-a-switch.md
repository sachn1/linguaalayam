---
id: TASK-34.2
title: 'Splitter slice 2: ''Built from'' line in search results, behind a switch'
status: Proposed
assignee: []
created_date: '2026-12-31T21:01:27Z'
updated_date: '2026-12-31T23:53:51Z'
field_updated_at:
  content: '2026-12-31T23:53:51.724Z'
labels:
  - product
  - language
milestone: m-7
dependencies:
  - TASK-34.1
  - TASK-74
parent_task_id: TASK-34
type: feature
ordinal: 76000
workflow_history:
  - at: '2026-12-31T21:01:29Z'
    status: Proposed
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Show the split as its own line, separate from the morphology label, for example ആൽ + തറ + ഇൽ (locative). A setting turns it on; it is off by default. Ship dark, check real words on production, then enable. Rolling back is turning the switch off. Text must work in both UI languages.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Separate element from the label, with a clear heading and a 'not sure' state where relevant
- [ ] #2 Switch off by default; documented
- [ ] #3 Enabled only once slice 1 precision meets the decided threshold (D6)
- [ ] #4 Production check on a list of real words before enabling
- [ ] #5 UI text available in English and Malayalam
- [ ] #6 linguaalayam/SKILLS.md: the answer LLM's 'out of scope' line on sandhi and samasam decomposition is updated so it can mention the verified split
<!-- AC:END -->
