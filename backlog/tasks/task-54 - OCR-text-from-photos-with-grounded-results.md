---
id: TASK-54
title: 'OCR: text from photos, with grounded results'
status: Proposed
assignee: []
created_date: '2026-12-30T18:02:49Z'
updated_date: '2026-12-31T23:27:39Z'
field_updated_at:
  content: '2026-12-31T23:27:39.341Z'
labels:
  - agentic
milestone: m-8
dependencies:
  - TASK-46
type: feature
ordinal: 54000
workflow_history:
  - at: '2026-12-30T18:02:51Z'
    status: Proposed
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Accept an image and look the words up. Compare Claude vision with an open model (e.g. Chandra OCR 2) on about 50 Malayalam photos; no reliable Malayalam benchmarks found.

Source: maintainer idea.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Own Malayalam test set
- [ ] #2 Results grounded through the same lookups
<!-- AC:END -->
