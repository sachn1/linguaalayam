---
id: TASK-16
title: Migration to Google Cloud Run and GeoIP analytics
status: Done
assignee:
  - '@sachn1'
created_date: '2026-10-02T12:00:00Z'
labels:
  - platform
milestone: m-5
dependencies: []
references:
  - https://github.com/sachn1/linguaalayam/releases/tag/v2.12.3
type: chore
ordinal: 16000
workflow_history:
  - at: '2026-10-02T12:00:00Z'
    status: Done
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Shipped in v2.12.0 to v2.12.3. Backfilled from docs/roadmap.md.
<!-- SECTION:DESCRIPTION:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
- **Migrated the app to Google Cloud Run** — scale-to-zero serverless hosting, replacing the always-on Hetzner VPS as the live deploy target. Postgres stays on Hetzner unchanged, reached from Cloud Run via Direct VPC egress + a Cloud Router/Cloud NAT static IP, allow-listed on Hetzner's firewall (see `terraform/` and `terraform/RUNBOOK.md`)
- **DNS cutover** — `linguaalayam.org`/`www.linguaalayam.org` now point at Cloud Run via Google-managed domain mappings (DNS-only, not Cloudflare-proxied — required for Google's managed TLS certificate issuance)
- **Hetzner kept as a manual rollback path** — the app container there is stopped (not deleted); `.github/workflows/cd.yml` can redeploy it on demand via `workflow_dispatch` if Cloud Run costs or behavior ever justify rolling back
- **GeoIP-based location analytics** — Cloud Run has no Cloudflare-style `CF-IPCountry`/`CF-Connecting-IP` header, so `/admin/analytics` now resolves city/region/country from a local MaxMind GeoLite2-City database (`observability/geoip.py`) instead; `scripts/backfill_geoip.py` retroactively resolved historical rows
- **Automated Cloud Run deploys** — `.github/workflows/cd-cloud-run.yml` builds, runs pending Alembic migrations via a Cloud Run Job, and deploys, replacing the manual `gcloud` commands used during the migration itself
<!-- SECTION:FINAL_SUMMARY:END -->
