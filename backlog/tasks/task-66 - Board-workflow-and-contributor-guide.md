---
id: TASK-66
title: Board workflow and contributor guide
status: Proposed
assignee: []
created_date: '2026-12-30T18:03:35Z'
updated_date: '2026-12-31T23:46:47Z'
field_updated_at:
  content: '2026-12-31T23:46:47.660Z'
labels:
  - platform
milestone: m-9
dependencies: []
type: docs
ordinal: 66000
workflow_history:
  - at: '2026-12-30T18:03:48Z'
    status: Proposed
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Document how the board works: master is the board, status travels with code, short-lived branches, outsiders propose via issue or PR. Update CONTRIBUTING and CLAUDE.md.

Written so far (CONTRIBUTING.md and CLAUDE.md): ideas become issues or small board-only task PRs; implementation is a separate PR that names its task and moves only its own task to Done. Open: an automatic workflow that turns a labelled issue into a draft task PR; a bump and deploy exclusion for `backlog/**` (TASK-63); retiring `docs/roadmap.md` in favour of the board.

Source: board setup.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 CONTRIBUTING planning section
- [ ] #2 Roadmap file removed and links updated
- [ ] #3 Proposing a task: open a PR titled docs: or chore: that adds one Proposed task; merging accepts it (no version bump)
- [ ] #4 Automation decided: a workflow that opens a draft task PR from a labelled issue, or no automation
<!-- AC:END -->
