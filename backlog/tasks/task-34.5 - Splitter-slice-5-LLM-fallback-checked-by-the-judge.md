---
id: TASK-34.5
title: 'Splitter slice 5: LLM fallback checked by the judge'
status: Proposed
assignee: []
created_date: '2026-12-31T21:01:36Z'
updated_date: '2026-12-31T23:27:37Z'
field_updated_at:
  content: '2026-12-31T23:27:37.388Z'
labels:
  - agentic
  - language
milestone: m-8
dependencies:
  - TASK-47
  - TASK-34.4
parent_task_id: TASK-34
type: feature
ordinal: 79000
workflow_history:
  - at: '2026-12-31T21:01:40Z'
    status: Proposed
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
When the earlier slices give nothing, an LLM may propose a split. It is shown only if every part verifies by dictionary lookup and the judge approves; otherwise nothing is shown. Cache verdicts per word. The judge model must be stronger than the proposer. Cost and latency measured; the web path must not wait on it.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Never shown without both the lookup check and the judge
- [ ] #2 Measured on the gold set, including the cases mlmorph gets wrong
- [ ] #3 Cost and latency recorded; verdicts cached
<!-- AC:END -->
