---
id: TASK-3
title: LLM adapters and MCP resources
status: Done
assignee:
  - '@sachn1'
created_date: '2026-05-09T12:00:00Z'
labels:
  - agentic
milestone: m-0
dependencies: []
references:
  - https://github.com/sachn1/linguaalayam/releases/tag/v0.4.0
type: feature
ordinal: 3000
workflow_history:
  - at: '2026-05-09T12:00:00Z'
    status: Done
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Shipped in v0.4.0. Backfilled from docs/roadmap.md.
<!-- SECTION:DESCRIPTION:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
- `LLMAdapter` ABC with `AnthropicAdapter`, `OpenAIAdapter`, `NoLLMAdapter`
- Provider selected via Hydra `_target_` — adding a new provider requires only a subclass and a YAML file
- `NoLLMAdapter` — no API key needed; synthesis returns formatted reranker output
- Remove HuggingFace text-generation; LLM is always API-backed or absent
- MCP resource `dictionary://{headword}` alongside the existing tools
<!-- SECTION:FINAL_SUMMARY:END -->
