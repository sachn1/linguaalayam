---
id: TASK-8
title: Logo, MCP setup page and OAuth for the Claude.ai connector
status: Done
assignee:
  - '@sachn1'
created_date: '2026-06-03T12:00:00Z'
labels:
  - platform
  - product
milestone: m-2
dependencies: []
references:
  - https://github.com/sachn1/linguaalayam/releases/tag/v2.3.5
type: feature
ordinal: 8000
workflow_history:
  - at: '2026-06-03T12:00:00Z'
    status: Done
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Shipped in v2.3.0 to v2.3.5. Backfilled from docs/roadmap.md.
<!-- SECTION:DESCRIPTION:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
- **Elephant logo** — amber elephant mark; transparent PNG; used as favicon, navbar logo, and PWA install icon
- **One-click MCP setup page** — `/mcp/setup` with prominent URL copy box, per-client step-by-step guide, and developer configs collapsed; connection test button
- **OAuth 2.0 for Claude.ai browser connector** — passthrough `OAuthAuthorizationServerProvider` (RFC 7591 dynamic registration, PKCE/S256, token refresh, revocation); `MCP_ISSUER_URL` env var; FastMCP 2.x wires all endpoints automatically
<!-- SECTION:FINAL_SUMMARY:END -->
