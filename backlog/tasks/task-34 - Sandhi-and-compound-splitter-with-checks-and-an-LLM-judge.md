---
id: TASK-34
title: Sandhi and samasam splitter, shown as a 'Built from' line (parent)
status: Proposed
assignee: []
created_date: '2026-12-30T18:01:30Z'
updated_date: '2026-12-31T23:27:23Z'
field_updated_at:
  content: '2026-12-31T23:27:23.318Z'
labels:
  - language
  - agentic
  - product
milestone: m-7
dependencies:
  - TASK-33
  - TASK-47
  - TASK-69
type: feature
ordinal: 34000
workflow_history:
  - at: '2026-12-30T18:01:33Z'
    status: Proposed
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Show learners how a compound word is built, for example ആൽത്തറയിൽ = ആൽ + തറ + ഇൽ (locative), and only when we are sure. Wrong linguistic output is not acceptable for this audience, so every shown split must pass a check and anything unverified shows nothing.

Why it is its own feature and not part of the labels: mlmorph is reliable when a word has one plausible parse (its own example ആൽത്തറയിൽ and മഴക്കാലം are right) but unreliable when several parses fit with nearly equal weights (കാലജ്ഞൻ: four analyses within 4 weight points, the correct one third). The author's blog and paper describe splitting as a core capability; neither publishes an accuracy figure for which analysis is preferred. See docs/morphology.md (PR #55).

Working rule (proposed, to be recorded as a decision): one stem is morphology, more than one stem is splitting. Morphology labels (pronoun, present verb of X) come from single-stem mlmorph analyses and are documented in docs/morphology.md (PR #55). Anything built from several parts is the splitter's job and is shown separately, never as a label.

Built in slices, each its own PR, in this order (see the subtasks): 1) mlmorph single-analysis splitter with no UI, 2) the 'Built from' line behind a switch that is off by default, 3) rules and sandhi from grammar texts with citations, 4) dictionary check of the parts, 5) LLM fallback checked by the judge. Slice 1 and 2 are enough to put a first version in front of users.

Source: maintainer request; investigation Dec 2026.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Acceptable wrong-split rate decided (decision D6) and recorded before anything is switched on
- [ ] #2 'Built from' line live in production for words that pass, with the switch documented
- [ ] #3 Unverified splits are never shown
- [ ] #4 Each tier measured against the verified gold set
<!-- AC:END -->
