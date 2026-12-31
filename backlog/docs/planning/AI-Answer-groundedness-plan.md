---
id: doc-2
title: AI Answer groundedness plan
created_date: '2026-12-31T21:16:18Z'
labels:
  - planning
  - grounding

---
# AI Answer groundedness — plan

Status: plan only, nothing implemented. Written on branch `feature/ai-groundedness`, which holds no code changes.

Board tasks: TASK-44 (groundedness eval set and metrics), TASK-47 (LLM judge and eval framework).

## Terminology

- **Grounding / groundedness**: every claim in the answer is backed by retrieved dictionary text.
- **RAG**: retrieval-augmented generation, the architecture we already use.
- **Attribution / citation verification**: checking that a cited quote really supports the claim.
- **Faithfulness**: metric for "is the answer supported by its sources".
- **Abstention**: refusing to answer when the evidence is weak.

100% certainty is not achievable for free-text generation; the goal is that unsupported claims are
impossible, detectable, or visibly labelled.

## Already in place

- Retrieval-only context for the LLM.
- Reason-then-quote prompt (`api/web/prompts.py`): per-word gloss, verbatim quote, or "not grounded".
- `verify_citations` (`api/web/decomposition.py`): quotes checked against the real entries for the
  claimed headword; citations ordered by input position.
- `has_confident_result` (`api/web/confidence.py`): retrieval confidence gate (0.80).
- Notebook evidence (`notebooks/sense_cleanup_llm_test.ipynb`): 16/17 words grounded, `അസുര` correctly
  refused, `ഇരിക്കുക` still fails.

## Phase 0 — decisions

- Target: "every claim cites a dictionary quote" (strict, recommended for words and short phrases) vs
  "no claim contradicts the dictionary".
- Ungrounded words: dropped from the answer, or kept with a visible label (recommended).

## Phase 1 — measure first

- Hand-curated groundedness set, about 30–40 Malayalam / Manglish / English phrases, including the
  known hard cases (`ഇരിക്കുക`, `അസുര`) and queries with no dictionary support.
- Metrics, with bootstrap CIs, logged to MLflow under `linguaalayam/eval/`:
  - citation validity (quote is real and matches the claimed headword; mechanical)
  - grounded rate (share of words cited)
  - correct abstention (unsupported words flagged, not forced)
  - answer faithfulness (judge LLM or NLI check of the prose against the cited quotes)
- Baseline on the current prompt and model (Qwen 3.5 9B) before any change.

## Phase 2 — visible trust signal

- Citation footer ("Dictionary sources"), collapsed by default, ordered by input position.
- Marker for ungrounded words; defined state when zero words ground.
- Structured output (per-word gloss + quote, then summary) so the prose cannot introduce words with no gloss.

## Phase 3 — answer-level verification

- Post-generation claim check against cited quotes; flag or regenerate once on failure.
- Abstention path: below the confidence gate, answer "not in the dictionary" instead of from model knowledge.

## Phase 4 — sense selection

- Rerank or pre-filter senses so the right one is not buried mid-list (`ഇരിക്കുക`). Measure against the Phase 1 set.

## Phase 5 — scope limits (cost control, not grounding)

- Length gate and session-cookie MCP nudge, per the existing design (memory: ai-answer-scope-limiting-design).

## Dependencies

- Gundert (ML→EN) would improve grounding once ingested; the eval set should not need changing when it lands.
