---
id: TASK-36
title: Morphology tree for search hits
status: Proposed
assignee: []
created_date: '2026-12-30T18:01:38Z'
updated_date: '2026-12-31T23:27:31Z'
field_updated_at:
  content: '2026-12-31T23:27:31.452Z'
labels:
  - language
milestone: m-7
dependencies:
  - TASK-33
type: feature
ordinal: 36000
workflow_history:
  - at: '2026-12-30T18:01:40Z'
    status: Proposed
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Use mlmorph's `Generator` to produce other inflected forms from a root and tag, to show on hits. Only `<past>` is known to generate reliably.

Source: roadmap Backlog.
Morphology side of the line (single stem, inflected forms from a root). Not part of the splitter.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Inflected forms shown for verbs
- [ ] #2 Checked against the gold approach, not shown if unverified
<!-- AC:END -->
