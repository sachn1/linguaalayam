---
id: TASK-45
title: Embedding fine-tuning research
status: Proposed
assignee: []
created_date: '2026-12-30T18:02:12Z'
updated_date: '2026-12-31T23:09:06Z'
field_updated_at:
  content: '2026-12-31T23:09:06.117Z'
labels:
  - search
  - eval
milestone: m-7
dependencies:
  - TASK-25
type: spike
ordinal: 45000
workflow_history:
  - at: '2026-12-30T18:02:15Z'
    status: Proposed
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Fine-tune LaBSE or e5-large on about 214,000 corpus pairs (definitions, synonyms, inflection pairs) with MultipleNegativesRankingLoss; rank-based eval, native-Malayalam sandhi battery. Earlier attempts did not help; fix data and evals first.

Source: retrieval research note.
Overlaps: Production embedding upgrade; On-device AI (a different, generative fine-tune).
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Training-pair exporter
- [ ] #2 Baseline comparison before any training
<!-- AC:END -->
