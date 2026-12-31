---
id: TASK-76
title: >-
  Agent-neutral project structure: rules, skills and enforcement so standing
  rules are not forgotten
status: Proposed
assignee: []
created_date: '2026-12-31T21:26:19Z'
updated_date: '2026-12-31T23:09:18Z'
field_updated_at:
  content: '2026-12-31T23:09:18.832Z'
labels:
  - platform
  - docs
milestone: m-9
dependencies:
  - TASK-63
priority: medium
type: chore
ordinal: 81000
workflow_history:
  - at: '2026-12-31T21:26:21Z'
    status: Proposed
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Standing rules (docstring style, one-line commits, no comments, prompts in prompts.py, branch names, never push master) live as prose in one long CLAUDE.md and in the maintainer's memory, and agents still miss them, for example the docstring rules. Give the repo a clear structure for agent guidance, modelled on github.com/ChrisWiles/claude-code-showcase (CLAUDE.md, .claude/ with settings and hooks, commands, skills, rules, agents, scheduled review workflows) but not tied to Claude: the same rules must work for any coding agent (Codex, Cursor, Copilot, Gemini and others) and for human contributors.

Ideas to evaluate, not decisions:
- One agent-neutral source of truth: AGENTS.md (the cross-tool convention) holding the rules, with CLAUDE.md reduced to a pointer plus Claude-specific notes. Short modular rule files (docstrings, commits and branches, tests, prompts, comments) instead of one long file.
- Enforce by machine wherever possible, because a rule written in prose is only a request: ruff pydocstyle (D rules, numpy convention) for docstrings, pre-commit and CI for lint, a commit-message check for the one-line conventional format. Check how far ruff goes on the 'one-line for private functions and tests, full numpy for public' rule and only write a custom check for what it cannot do.
- Agent-side extras where an agent supports them: hooks that run lint after edits, slash commands or skills for recurring jobs (review a PR, write a test, add a corpus, add an LLM provider), the existing code-reviewer agent kept in sync with the rules.
- Optional scheduled review workflows, later, after cost and noise are weighed.
- Keep the memory file and the repo rules from drifting apart: anything the maintainer repeats more than twice becomes a rule in the repo or a lint check.

Source: maintainer request, Dec 2026.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Inventory of the standing rules, each marked: already enforced by tooling, enforceable with tooling, or prose only
- [ ] #2 A written structure decided: where the single source of truth lives and what each agent-specific file contains
- [ ] #3 Docstring rules enforced by lint where possible and the remainder written as a short rule file
- [ ] #4 A test: a fresh agent session given a task that touches docstrings, commits and branches follows the rules, or fails a check
- [ ] #5 Follow-up tasks for anything too large for this ticket
<!-- AC:END -->
