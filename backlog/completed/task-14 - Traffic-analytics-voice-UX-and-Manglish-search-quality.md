---
id: TASK-14
title: Traffic analytics, voice UX and Manglish search quality
status: Done
assignee:
  - '@sachn1'
created_date: '2026-07-23T12:00:00Z'
labels:
  - platform
  - search
  - performance
milestone: m-4
dependencies: []
references:
  - https://github.com/sachn1/linguaalayam/releases/tag/v2.10.0
type: enhancement
ordinal: 14000
workflow_history:
  - at: '2026-07-23T12:00:00Z'
    status: Done
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Shipped in v2.9.0 to v2.10.0. Backfilled from docs/roadmap.md.
<!-- SECTION:DESCRIPTION:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
- **Traffic/usage analytics** — `request_log` table + `RequestLoggingMiddleware` logs real search-bar queries (route type, search term, IP/country, bot heuristic); `/admin/analytics` dashboard (HTMX-polling, HTTP Basic Auth) shows traffic by route, top search terms, top clients, and outbound-link clicks
- **Click-beacon tracking** — `POST /track/click` (label allow-list) covers interactions with no server route of their own: handwriting trace (`jayasree`), the romanise toggle (`ml2en`), voice search (`web_speech`), and outbound links (GitHub, docs, mlmorph credit)
- **Route classification fixes** — `/mcp/setup` (human page view) no longer conflated with `/mcp` (actual AI-assistant protocol traffic); `/docs` classified as `api_docs` instead of falling into a generic bucket; top user agents shown, static assets split out of the "other" bucket
- **Voice search language picker** — flag icon grouped directly against the mic button (not elsewhere on the page) so it reads unambiguously as "language to speak," not an interface/search-language setting; a first-time onboarding modal (opened by either the mic or the flag) replaces the previous silent browser-locale default
- **Manglish/English ambiguity handling** — words valid in both (e.g. *kali* → the goddess Kali, or *കലി*, "anger") now show the confident English result plus a collapsed "Did you mean this in Malayalam?" suggestion (Varnam candidates capped at 5), instead of silently picking one interpretation
- **Search-quality fixes** — Varnam candidates are validated via exact/lemma lookup instead of fuzzy match, eliminating false "did you mean" links to words that don't actually exist; fallback triggers (Varnam, semantic) now check for a *confident* result, not just a non-empty one, so weak spelling coincidences (e.g. "kundi" matching unrelated entries like "Kunti" at 30%) no longer silently block better matches or show a misleading empty "0 results" heading
- **Search box sync** — clicking a definition word-link or a "did you mean" suggestion now updates the visible search box to match, instead of leaving it showing the original query
<!-- SECTION:FINAL_SUMMARY:END -->
