---
id: m-9
title: "M9 · Infrastructure and cost — reliable and cheap to run"
creation_key: "e41ae608-6f6a-4e1f-bb02-7c948cfb1254"
---

## Description

**M9 · Infrastructure and cost** — reliable and cheap to run.

**Objective.** Run the app reliably at the lowest sensible cost, with a deploy pipeline that cannot fail silently.

**Questions this milestone answers**
- Is moving back to a single Hetzner server worth the lost scale-to-zero, given current traffic and cost?
- Is the deploy chain safe: token expiry, key rotation, board-only merges not deploying?
- What analytics do we need, and what is the cheapest way to get them?
- What repo and board tooling keeps the project easy to maintain, for agents as well as people?

**Done when (proposed; the numbers are yours to set)**
- The hosting decision is made and, if it is a move, carried out with a rollback path.
- A monthly cost target is set and met.
- The deploy pipeline has no known silent failure modes.
