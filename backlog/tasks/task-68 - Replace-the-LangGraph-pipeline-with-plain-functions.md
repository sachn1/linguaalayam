---
id: TASK-68
title: Replace the LangGraph pipeline with plain functions
status: Proposed
assignee: []
created_date: '2026-12-30T21:03:29Z'
updated_date: '2026-12-31T23:08:35Z'
field_updated_at:
  content: '2026-12-31T23:08:35.617Z'
labels:
  - agentic
milestone: m-8
dependencies: []
type: chore
ordinal: 68000
workflow_history:
  - at: '2026-12-30T21:03:31Z'
    status: Proposed
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The only caller of the 4-step LangGraph pipeline (`rag/pipeline.py`) is the `poetry run rag` CLI. It has no loops, persisted state or parallel branches, so plain functions with one `if` do the same job. The web synthesis code imports prompt strings and a formatter from that file; move them to `prompts.py`. LangChain adapters stay for now (provider swapping); revisit later.

Source: maintainer idea; code check Dec 2026 (CLAUDE.md wrongly says MCP, REST and eval use the pipeline).
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 CLI behaviour unchanged; pipeline tests ported
- [ ] #2 langgraph removed from dependencies
- [ ] #3 Prompt strings moved to prompts.py; CLAUDE.md and architecture docs corrected
- [ ] #4 Decision recorded: LangGraph not needed for this scope
<!-- AC:END -->
