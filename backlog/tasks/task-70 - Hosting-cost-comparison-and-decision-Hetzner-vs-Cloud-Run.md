---
id: TASK-70
title: Move hosting back to Hetzner to cut cost
status: Proposed
assignee: []
created_date: '2026-12-30T21:03:35Z'
updated_date: '2026-12-31T23:09:11Z'
field_updated_at:
  content: '2026-12-31T23:09:11.140Z'
labels:
  - platform
milestone: m-9
dependencies: []
type: chore
ordinal: 70000
workflow_history:
  - at: '2026-12-30T21:03:37Z'
    status: Proposed
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Run the app and the database on the one Hetzner server again and retire the Cloud Run setup, because the split costs more than the traffic justifies (traffic is low and the app is not yet at the point of paying for serverless).

Numbers (maintainer, Dec 2026): Hetzner EUR 8.32/month (Jun-Nov 2026, about EUR 50 total). GCP about EUR 6.40/month since Sept (about EUR 15-16 so far): about EUR 4 networking (Cloud NAT gateway uptime and static IP), about EUR 1.40 Artifact Registry, rest taxes, with min instances 0. Combined about EUR 14.70/month today vs about EUR 8.30 on Hetzner alone, saving about EUR 6.40/month. A third option, keeping Cloud Run without NAT (about EUR 10.70), needs the database reachable over public TLS and is weaker security.

Side effects to handle: cold starts disappear; app and database on one host removes a network hop per query (relevant to the performance audit); the embedding model must fit in the server's RAM; GeoIP analytics and the MCP OAuth issuer URL depend on the domain and proxy setup; the Android app and Claude.ai connector point at the production URL.

Source: maintainer decision on cost. A dormant Hetzner deploy workflow (`cd.yml`) already exists.
Overlaps: Performance and cost audit (measure latency before and after).
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Hetzner server size confirmed to fit app plus embedding model (RAM and disk)
- [ ] #2 Deploy workflow reactivated and tested; DNS, TLS and secrets moved; production URL unchanged for the Android app and MCP connector
- [ ] #3 Search latency and cold start measured before and after
- [ ] #4 GeoIP analytics and admin dashboard verified on the new setup
- [ ] #5 Cloud Run service, Cloud NAT, static IP and Artifact Registry shut down only after a verified period, via terraform/scripts/safe-apply.sh (never a bare apply)
- [ ] #6 CLAUDE.md, architecture docs and RUNBOOK updated; monthly cost confirmed
<!-- AC:END -->
