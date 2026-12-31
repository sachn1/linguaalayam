---
id: TASK-50
title: Guardrails and rate limits
status: Proposed
assignee: []
created_date: '2026-12-30T18:02:33Z'
updated_date: '2026-12-31T23:08:37Z'
field_updated_at:
  content: '2026-12-31T23:08:37.938Z'
labels:
  - agentic
  - platform
milestone: m-8
dependencies: []
type: feature
ordinal: 50000
workflow_history:
  - at: '2026-12-30T18:02:36Z'
    status: Proposed
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Input: length, scope and request rate (no rate limiting exists today; SECURITY.md lists it out of scope). Output: every cited headword comes from a tool result (extends `verify_citations`). Also the AI Answer length gate: skip decomposition above a word ceiling and nudge heavy users to MCP via a session-cookie counter (open: ceiling, threshold, nudge vs block, docs link).

Source: plan; roadmap Backlog; scope-limiting design.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Limits on public routes; SECURITY.md updated
- [ ] #2 Guardrails tested with abusive and out-of-scope inputs
- [ ] #3 Citation check covers agent output
- [ ] #4 Length-gate decisions recorded; friendly message, not an error
<!-- AC:END -->
