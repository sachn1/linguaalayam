---
id: TASK-34.3
title: 'Splitter slice 3: sandhi rules from grammar texts, with citations'
status: Proposed
assignee: []
created_date: '2026-12-31T21:01:30Z'
updated_date: '2026-12-31T23:38:52Z'
field_updated_at:
  content: '2026-12-31T23:38:52.663Z'
labels:
  - language
  - data
milestone: m-7
dependencies:
  - TASK-69
  - TASK-74
  - TASK-34.1
references:
  - https://books.sayahna.org/ml/pdf/kerala-panineeyam-2.1.pdf
parent_task_id: TASK-34
type: feature
ordinal: 77000
workflow_history:
  - at: '2026-12-31T21:01:32Z'
    status: Proposed
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Rule-based splits and the named sandhi change at each join (for example consonant doubling after ൽ: ആൽ + തറ + ഇൽ gives ആൽത്തറയിൽ), taken from the grammar-text corpus so each shown rule can cite its source. Check the licence of each text first.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Each rule cites text and section
- [ ] #2 Rules tested on the gold set; wrong rules removed
- [ ] #3 Only splits whose rule and parts verify are shown
<!-- AC:END -->
