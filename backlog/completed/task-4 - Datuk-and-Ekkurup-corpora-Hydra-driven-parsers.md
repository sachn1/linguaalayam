---
id: TASK-4
title: Datuk and Ekkurup corpora, Hydra-driven parsers
status: Done
assignee:
  - '@sachn1'
created_date: '2026-05-30T12:00:00Z'
labels:
  - data
milestone: m-0
dependencies: []
references:
  - https://github.com/sachn1/linguaalayam/releases/tag/v0.5.0-rc.0
type: feature
ordinal: 4000
workflow_history:
  - at: '2026-05-30T12:00:00Z'
    status: Done
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Shipped in v0.5.0-rc.0. Backfilled from docs/roadmap.md.
<!-- SECTION:DESCRIPTION:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
- **Datuk** — ML→ML corpus (Malayalam headwords with Malayalam definitions)
- **Ekkurup** — EN→ML thesaurus (synset entries with grouped EN synonyms and ML translations)
- Per-corpus filtering in retrieval via `source` parameter on all three tools
- Hydra-driven corpus parsers — adding a corpus requires only a YAML config entry, no Python change
- Code quality sweep — dead code removed, encapsulation fixed, silent failures logged
<!-- SECTION:FINAL_SUMMARY:END -->
