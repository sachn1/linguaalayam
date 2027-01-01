---
id: TASK-79
title: Serverless inference for fine-tuned or hosted models
status: Proposed
assignee: []
created_date: '2026-12-31T23:53:59Z'
labels:
  - platform
  - agentic
milestone: m-9
dependencies: []
type: spike
ordinal: 84000
workflow_history:
  - at: '2026-12-31T23:54:01Z'
    status: Proposed
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
From the old roadmap: serve a fine-tuned or larger model through pay-per-request serverless inference (for example Modal or RunPod) so there is no idle GPU cost. Only relevant if fine-tuning (TASK-45) or a self-hosted model (TASK-49) goes ahead.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Cost and cold-start measured for one provider against the Together AI default
<!-- AC:END -->
