---
id: m-8
title: "M8 · LLM-first RAG — grounded answers with guardrails and evals"
creation_key: "7b568e24-3170-45d2-b76e-88c73e922507"
---

## Description

**M8 · LLM-first RAG** — grounded answers with guardrails and evals.

**Objective.** Make the answer genuinely retrieval-augmented generation: LLM-first, with the model choosing tools, every claim traceable to a source, and cost and abuse under control.

**Questions this milestone answers**
- Can a plain tool loop on Qwen, without LangGraph, choose the right dictionary tool reliably?
- How do we measure answer quality offline (groundedness, an LLM judge) and online (tracing, monitoring)?
- What guardrails and per-IP rate limits keep cost and abuse bounded?
- Which extra tools add citations that are worth their risk (web search, OCR, grammar texts)?
- Do RRF, ranking and decision models help the agent's retrieval, as for M7?

**Done when (proposed; the numbers are yours to set)**
- The agent loop runs on Qwen and meets an agreed score on a tool-choice eval set.
- Offline groundedness and judge evals exist, and online tracing is live.
- Guardrails and per-IP rate limits are on in production.
- Answers show where each claim came from, and unsupported claims are visibly marked.

Shares the RRF and ranking study (TASK-26) with M7.
