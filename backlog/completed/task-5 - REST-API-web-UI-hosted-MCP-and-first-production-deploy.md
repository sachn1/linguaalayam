---
id: TASK-5
title: REST API, web UI, hosted MCP and first production deploy
status: Done
assignee:
  - '@sachn1'
created_date: '2026-05-31T12:00:00Z'
labels:
  - platform
  - product
milestone: m-1
dependencies: []
references:
  - https://github.com/sachn1/linguaalayam/releases/tag/v2.0.3
type: feature
ordinal: 5000
workflow_history:
  - at: '2026-05-31T12:00:00Z'
    status: Done
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Shipped in v1.0.0 to v2.0.3. Backfilled from docs/roadmap.md.
<!-- SECTION:DESCRIPTION:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
- Thin FastAPI layer over `DictionaryTools` — `/lookup/exact`, `/lookup/fuzzy`, `/lookup/semantic`
- Web UI — HTMX + Jinja2 served from FastAPI; settings sidebar, structured POS-grouped results, live filter refresh
- Hosted MCP server at `/mcp` — zero-config for AI clients (`{ "url": "https://linguaalayam.org/mcp" }`)
- Bring-your-own-key LLM synthesis (Anthropic / OpenAI) — key stored in browser localStorage, injected as request header, never persisted server-side
- Self-hosted deployment on Hetzner CX33 (Nuremberg, €7.72/month) — Docker Compose, nginx reverse proxy
- Domain and HTTPS — [linguaalayam.org](https://linguaalayam.org) live with Let's Encrypt cert
- CI/CD — GitHub Actions deploy to VPS on `bump:` commit via forced-command SSH key
- User guide, MCP client setup guide (Claude Code, Claude Desktop, Cursor, Windsurf, Cline, Continue)
- CPU-only PyTorch in Docker — explicit `pytorch-cpu` source, no CUDA packages on VPS
<!-- SECTION:FINAL_SUMMARY:END -->
