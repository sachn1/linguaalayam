---
id: TASK-75
title: Investigate Groma for an auto-generated architecture map
status: Proposed
assignee: []
created_date: '2026-12-31T21:23:44Z'
updated_date: '2026-12-31T23:09:17Z'
field_updated_at:
  content: '2026-12-31T23:09:17.606Z'
labels:
  - docs
milestone: m-9
dependencies:
  - TASK-63
priority: low
type: spike
ordinal: 80000
workflow_history:
  - at: '2026-12-31T21:23:46Z'
    status: Proposed
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Try groma.md (MIT, github.com/MrLesk/Groma.md), which scans code into a C4 architecture map saved as Markdown in Git and can pin Backlog.md tasks onto the components they touch. Goal: decide whether it replaces or complements the hand-written docs/architecture.md, which has drifted before.

Do the trial on a throwaway branch or folder first; nothing goes into the repo until the outcome is decided.

Open questions: how well its scanners handle Python, FastAPI and HTMX; how much hand-curation the map needs; extra repo files (a groma/ folder) and a Node dependency; whether PR diffs and groma lint are worth running in CI; that a docs-only merge still deploys unless the bump workflow ignores it (TASK-63).

Source: maintainer suggestion, Dec 2026.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Scan run on the repo and the resulting map reviewed by the maintainer
- [ ] #2 Written verdict: adopt, adopt for some parts only, or skip, with reasons
- [ ] #3 If adopted: follow-up task covering the PR, CI step and what happens to docs/architecture.md
<!-- AC:END -->
