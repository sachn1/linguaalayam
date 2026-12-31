---
id: m-7
title: "M7 · Data and retrieval — correct, complete results in both languages"
creation_key: "79a54874-33c3-4f13-8639-3338b57347f5"
---

## Description

**M7 · Data and retrieval** — correct, complete results in both languages.

**Objective.** Search and data are as correct and complete as we can make them, in both Malayalam and English, so a learner can trust any result. The target is no known wrong answers on verified sets, not an unmeasured claim of zero errors.

**Questions this milestone answers**
- Which queries fail today, and is the cause the data, the recall, or the ranking?
- Does more data (the Gundert dictionary) add measurable coverage?
- Does a grammar-text knowledge base (sandhi and samasam) add coverage or correctness, and can we cite it?
- Does hybrid retrieval (BM25 plus embeddings, fused with RRF) with a ranker or a trained decision model beat the current pipeline?
- Which morphology labels and compound splits are verified well enough to show?

**Done when (proposed; the numbers are yours to set)**
- Retrieval evals on the full database meet agreed hit@1, hit@k and MRR for Malayalam and for English queries.
- A verified gold set exists, and everything shown to a learner (labels, splits) is checked against it.
- Each candidate source or knowledge base is adopted for a measured gain or dropped with a reason.

Shares the RRF and ranking study (TASK-26) with M8.
