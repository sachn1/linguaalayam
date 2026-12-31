---
id: TASK-33
title: Verified gold set of splits and morphology labels
status: Proposed
assignee: []
created_date: '2026-12-30T18:01:26Z'
updated_date: '2026-12-31T23:27:22Z'
field_updated_at:
  content: '2026-12-31T23:27:22.187Z'
labels:
  - language
  - eval
milestone: m-7
dependencies: []
type: task
ordinal: 33000
workflow_history:
  - at: '2026-12-30T18:01:29Z'
    status: Proposed
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
A set of Malayalam words with the correct answer, marked by a Malayalam speaker, so we can measure mlmorph, the splitter and the judge instead of guessing. Without it no splitter slice can be turned on.

Seed material already exists (git-ignored, in data/eval/review/): compound_review.csv (40 words with a proposed 'compound of A + B', plus മഴക്കാലം), split_review.csv (100 random mlmorph splits with meanings) and label_review.csv (80 words, labels before and after PR #55). Each has a verdict column for right, wrong or unsure.

Cases to cover on purpose: clean compounds (ആൽത്തറയിൽ, മഴക്കാലം); ambiguous ones where mlmorph ranks the wrong split first (കാലജ്ഞൻ: correct is കാലം + ജ്ഞൻ); things that look like compounds but are not (എന്നാലും, അലമ്പൽ); words with a junk analysis (ഇടി, മകൾ).

Needs the maintainer's review; a second Malayalam reader would make it stronger.

Working rule (proposed, to be recorded as a decision): one stem is morphology, more than one stem is splitting. Morphology labels (pronoun, present verb of X) come from single-stem mlmorph analyses and are documented in docs/morphology.md (PR #55). Anything built from several parts is the splitter's job and is shown separately, never as a label.

Source: investigation Dec 2026.
Prerequisite for: all splitter slices; the morphology tree.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Maintainer has marked right/wrong/unsure in compound_review.csv, split_review.csv and label_review.csv
- [ ] #2 Set extended to 150-200 words covering the four case types above, each with the correct split and inflection
- [ ] #3 Decided where the set lives so it is reviewable in git (data/** is git-ignored)
- [ ] #4 Measured and recorded: how often mlmorph's single-analysis split is right, and how often its top-ranked split is right when several compete
<!-- AC:END -->
