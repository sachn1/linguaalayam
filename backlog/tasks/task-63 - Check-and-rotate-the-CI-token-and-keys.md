---
id: TASK-63
title: Deploy pipeline hygiene
status: Proposed
assignee: []
created_date: '2026-12-30T18:03:23Z'
updated_date: '2026-12-31T23:09:09Z'
field_updated_at:
  content: '2026-12-31T23:09:09.888Z'
labels:
  - platform
milestone: m-9
dependencies: []
type: chore
ordinal: 63000
workflow_history:
  - at: '2026-12-30T18:03:26Z'
    status: Proposed
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
`BUMP_TOKEN` was last set 2026-09-13; if it expired, the version bump fails and the production deploy never starts. Check expiry, confirm the server-side Together key was rotated, document the fallback (run Deploy to Cloud Run manually), and exclude `backlog/**` in the bump workflow so board-only merges don't deploy.

Source: investigation Dec 2026; board setup.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Token expiry known and noted; fallback documented
- [ ] #2 Together key rotation confirmed
- [ ] #3 A backlog-only merge triggers no deploy
<!-- AC:END -->
