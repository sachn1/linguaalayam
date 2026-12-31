---
id: TASK-49
title: Provider-swappable agent and AI Answer on Qwen
status: Proposed
assignee: []
created_date: '2026-12-30T18:02:29Z'
updated_date: '2026-12-31T23:08:36Z'
field_updated_at:
  content: '2026-12-31T23:08:36.722Z'
labels:
  - agentic
  - platform
milestone: m-8
dependencies:
  - TASK-46
type: feature
ordinal: 49000
workflow_history:
  - at: '2026-12-30T18:02:32Z'
    status: Proposed
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Run the same evals on Qwen via TogetherAI. Only `Qwen/Qwen3.5-9B` was listed as a serverless Qwen chat model in Dec 2026; other Qwen models were scheduled for removal with no replacement. Keep the model swappable.

Source: plan; Together docs.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Side-by-side results vs Claude
- [ ] #2 Fallback model configured
<!-- AC:END -->
