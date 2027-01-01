---
id: TASK-72
title: Prefer a confident whole-phrase match over per-word decomposition
status: Done
assignee:
  - '@sachn1'
created_date: '2026-12-31T14:41:09Z'
updated_date: '2026-12-31T22:52:15Z'
field_updated_at:
  status: '2026-12-31T22:52:15.286Z'
labels:
  - search
  - agentic
milestone: m-6
dependencies:
  - TASK-21
  - TASK-22
references:
  - https://github.com/sachn1/linguaalayam/pull/57
  - 'branch: bugfix/prefer-whole-phrase-match'
type: bug
ordinal: 72000
workflow_history:
  - at: '2026-12-31T14:41:11Z'
    status: In Progress
  - at: '2026-12-31T22:52:15Z'
    from: In Progress
    status: Done
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
A real multi-word headword (e.g. Mexican mint) now wins over per-word decomposition that finds an unrelated sense of one word. Split out of the Manglish commit; includes a regression test that fails on master. Independent of the other rollout steps.
<!-- SECTION:DESCRIPTION:END -->
