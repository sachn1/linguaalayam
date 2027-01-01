---
id: TASK-46
title: 'Notebook agent: Anthropic SDK tool loop over the dictionary tools'
status: Proposed
assignee: []
created_date: '2026-12-30T18:02:16Z'
updated_date: '2026-12-31T23:08:29Z'
field_updated_at:
  content: '2026-12-31T23:08:29.359Z'
labels:
  - agentic
milestone: m-8
dependencies: []
type: feature
ordinal: 46000
workflow_history:
  - at: '2026-12-30T18:02:19Z'
    status: Proposed
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
A hand-written tool loop (exact, fuzzy, semantic, word analysis) in a notebook with token and cost logging; learn tool use before choosing a framework. LangGraph is not needed yet.

Source: maintainer request.
Overlaps: Tool-choice eval set.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Notebook runs the loop with stop conditions and error handling
- [ ] #2 Cost per question logged
<!-- AC:END -->
