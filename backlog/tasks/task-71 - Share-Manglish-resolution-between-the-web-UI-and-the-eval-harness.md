---
id: TASK-71
title: Share Manglish resolution between the web UI and the eval harness
status: Done
assignee:
  - '@sachn1'
created_date: '2026-12-31T14:02:03Z'
updated_date: '2026-12-31T22:42:29Z'
field_updated_at:
  content: '2026-12-31T22:42:20.149Z'
  status: '2026-12-31T22:42:29.059Z'
labels:
  - search
  - language
milestone: m-6
dependencies:
  - TASK-21
  - TASK-22
references:
  - 'branch: eval/expand-intent-coverage (commit 134861c)'
  - https://github.com/sachn1/linguaalayam/pull/56
  - 'branch: feature/share-manglish-resolution'
type: feature
ordinal: 1000
workflow_history:
  - at: '2026-12-31T14:02:05Z'
    status: In Progress
  - at: '2026-12-31T22:42:18Z'
    checked: {ac: [1]}
  - at: '2026-12-31T22:42:19Z'
    checked: {ac: [2]}
  - at: '2026-12-31T22:42:20Z'
    checked: {ac: [3]}
  - at: '2026-12-31T22:42:29Z'
    from: In Progress
    status: Done
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Move the core Manglish/Varnam resolution into `rag/manglish.py` so the web UI and the eval harness run the same code (evals never exercised Varnam before). The same commit also changes `web/routes.py`: single-word queries prefer a whole-phrase result over decomposition, and multi-word queries do so only when the phrase match is confident. That is a user-visible production change, so review and smoke-test it on its own. Code exists as commit 134861c on eval/expand-intent-coverage; backed up outside the repo.

Rollout step 3 of the eval-branch plan.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Refactor and behaviour change reviewed separately
- [x] #2 Tests cover the single-word and phrase-confidence cases
- [x] #3 Production smoke check: Manglish words and a multi-word phrase
<!-- AC:END -->
