---
id: TASK-11
title: ml2en romanisation, mlmorph labels, voice search and data attribution
status: Done
assignee:
  - '@sachn1'
created_date: '2026-06-07T12:00:00Z'
labels:
  - language
  - product
milestone: m-3
dependencies: []
references:
  - https://github.com/sachn1/linguaalayam/releases/tag/v2.7.3
type: feature
ordinal: 11000
workflow_history:
  - at: '2026-06-11T12:00:00Z'
    status: Done
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Shipped in v2.7.0 to v2.7.3. Backfilled from docs/roadmap.md.
<!-- SECTION:DESCRIPTION:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
- **ml2en romanisation** — swapped ISO 15919 for informal ml2en; correct chillu handling (ൺ→n, ൽ→l, ർ→r); romanisation now covers Datuk definitions and Ekkurup Malayalam synonym groups
- **Morphological analysis** — `mlmorph` integration; human-readable labels per headword (e.g. *past verb of ഓടുക*); shown inline in results
- **Voice search** — Web Speech API mic button with EN/ML language toggle; hidden on unsupported browsers; `ml-IN` recognition returns Malayalam Unicode script
- **Mobile layout** — header stacks logo above tagline on ≤600px; fixes cramped Android TWA layout
- **Open data attribution** — `DATA_SOURCES.md` with per-dataset authors and licences (ODbL for Olam/Datuk, CC BY-SA 4.0 for Ekkurup by E.K. Kurup); footer and settings sidebar updated
- **Service worker v2** — static assets cached first, pages network-first with offline fallback
<!-- SECTION:FINAL_SUMMARY:END -->
