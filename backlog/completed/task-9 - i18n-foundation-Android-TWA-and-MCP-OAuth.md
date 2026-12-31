---
id: TASK-9
title: i18n foundation, Android TWA and MCP OAuth
status: Done
assignee:
  - '@sachn1'
created_date: '2026-06-04T12:00:00Z'
labels:
  - product
  - platform
milestone: m-3
dependencies: []
references:
  - https://github.com/sachn1/linguaalayam/releases/tag/v2.5.0
type: feature
ordinal: 9000
workflow_history:
  - at: '2026-06-04T12:00:00Z'
    status: Done
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Shipped in v2.4.0 to v2.5.0. Backfilled from docs/roadmap.md.
<!-- SECTION:DESCRIPTION:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
- **i18n foundation** — EN/ML locale bundles complete; architecture is locale-file-based (drop a new JSON in `static/locales/` to add a language); additional UI languages tracked in backlog
- **Android TWA** — PWA icons generated (48–512px PNG + maskable); `manifest.json` updated for Android; `/.well-known/assetlinks.json` endpoint live; `android/twa-manifest.json` (Bubblewrap config) checked in; `android/README.md` documents full build + Play Store publish flow
- **MCP OAuth** — passthrough OAuth 2.0 (RFC 7591 dynamic registration, PKCE/S256); root-level proxy so origin-based clients (Claude Desktop, Inspector) and path-aware clients both work from the URL alone
<!-- SECTION:FINAL_SUMMARY:END -->
