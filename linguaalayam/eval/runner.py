"""Eval runner — runs all three retrieval tools against the eval dataset and scores results.

LLM-free by design: uses regex-only query understanding so results are deterministic
and no API key is needed. Measures retrieval quality only; answer quality is separate.
"""

from __future__ import annotations

import time
from collections.abc import Callable

from omegaconf import DictConfig

from linguaalayam.eval.dataset import EvalQuery, load_dataset
from linguaalayam.eval.metrics import QueryResult
from linguaalayam.normalisation import strip_homograph_suffix
from linguaalayam.rag.manglish import resolve_manglish_candidates
from linguaalayam.rag.query_understanding import understand_query
from linguaalayam.rag.tools import DictionaryTools, merge_candidates

SemanticFn = Callable[[str, str | None, int], list[dict]]

# Mirrors api/web/confidence.py's MIN_CONFIDENT_SCORE — same bar for "is this
# result actually worth showing," reused here to score true-negative queries
# (a correct retrieval for one of these is confidently finding nothing).
_MIN_CONFIDENT_SCORE = 0.80


def _expected_headwords(q: EvalQuery) -> list[str]:
    """Return every headword that counts as a correct answer for `q`."""
    return [q.expected_headword, *(q.acceptable_headwords or [])]


def _find_rank(acceptable: set[str], candidates: list[dict]) -> int | None:
    """Return the best (lowest) 1-based rank of any acceptable headword, or None.

    Headwords are compared without their homograph number, so ``acceptable`` holds
    base forms and a candidate ``പുഴ2`` counts as ``പുഴ``.
    """
    for i, c in enumerate(candidates, 1):
        if strip_homograph_suffix(c["headword"].lower()) in acceptable:
            return i
    return None


def _has_confident_result(candidates: list[dict]) -> bool:
    """Return whether any candidate would actually be shown as a confident match."""
    return any(
        c["match_type"] in ("exact", "lemma") or c["score"] >= _MIN_CONFIDENT_SCORE
        for c in candidates
    )


def _eval_query(
    q: EvalQuery,
    tools: DictionaryTools,
    top_k: int,
    fuzzy_threshold: float,
    fuzzy_limit: int,
    semantic_fn: SemanticFn | None = None,
) -> QueryResult:
    """Run all three retrieval tools against a single query and score the result.

    Parameters
    ----------
    semantic_fn : callable or None
        If provided, replaces ``tools.semantic_lookup`` for this query.
        Signature: ``(query_text, source, top_k) -> list[dict]``.
        Used to test candidate embedding models without re-ingesting the DB.
    """
    t0 = time.perf_counter()

    # Regex-only understanding — no LLM, keeps eval deterministic and free
    qu = understand_query(q.query, llm=None)
    headword = qu.headword

    exact = tools.exact_lookup(headword, source=q.source)
    fuzzy = tools.fuzzy_lookup(
        headword, source=q.source, threshold=fuzzy_threshold, top_k=fuzzy_limit
    )

    if semantic_fn is not None:
        semantic = semantic_fn(q.query, q.source, top_k)
    else:
        semantic = tools.semantic_lookup(q.query, top_k=top_k, source=q.source)

    # Manglish/Varnam resolution is production behaviour (the web layer's
    # resolve_manglish calls the same core function) — a no-op for non-Latin
    # queries, not a web-only concern to leave untested here. Ranked ahead of
    # fuzzy/semantic: every manglish candidate is already validated via
    # exact/lemma lookup (see resolve_manglish_candidates), so it's exact-tier
    # confidence — semantic_lookup on a bare Latin string returns nearest-
    # neighbour noise with no real relevance, and must not crowd it out of
    # top_k before scoring ever sees it.
    manglish = [
        entry
        for _, entries in resolve_manglish_candidates(headword, tools, q.source).candidates
        for entry in entries
    ]

    merged = merge_candidates([exact, manglish, fuzzy, semantic])
    top = merged[:top_k]

    latency_ms = (time.perf_counter() - t0) * 1000

    if q.expected_headword is None:
        correctly_declined = not _has_confident_result(top)
        return QueryResult(
            query=q.query,
            expected_headword=None,
            intent=q.intent,
            source=q.source,
            extracted_headword=headword,
            retrieved_headwords=[c["headword"] for c in top],
            hit_at_1=correctly_declined,
            hit_at_k=correctly_declined,
            reciprocal_rank=1.0 if correctly_declined else 0.0,
            tool_attribution=None,
            latency_ms=latency_ms,
        )

    acceptable = {strip_homograph_suffix(h.lower()) for h in _expected_headwords(q)}
    rank = _find_rank(acceptable, top)

    tool_attribution = None
    if rank is not None:
        matched = next(
            c for c in top if strip_homograph_suffix(c["headword"].lower()) in acceptable
        )
        tool_attribution = matched["match_type"]

    return QueryResult(
        query=q.query,
        expected_headword=q.expected_headword,
        intent=q.intent,
        source=q.source,
        extracted_headword=headword,
        retrieved_headwords=[c["headword"] for c in top],
        hit_at_1=rank == 1,
        hit_at_k=rank is not None,
        reciprocal_rank=1.0 / rank if rank is not None else 0.0,
        tool_attribution=tool_attribution,
        latency_ms=latency_ms,
    )


def run_eval(
    tools: DictionaryTools,
    cfg: DictConfig,
    queries: list[EvalQuery] | None = None,
    semantic_fn: SemanticFn | None = None,
) -> list[QueryResult]:
    """Run retrieval evaluation against a labeled query dataset.

    Parameters
    ----------
    tools : DictionaryTools
        Retrieval tools backed by a live database session.
    cfg : DictConfig
        Eval configuration; recognised keys: ``dataset``, ``top_k``,
        ``fuzzy_threshold``, ``fuzzy_limit``.
    queries : list[EvalQuery] or None
        Pre-loaded queries. If ``None``, loaded from ``cfg.dataset``.
    semantic_fn : callable or None
        If provided, replaces DB-backed semantic search. Use to test
        candidate embedding models without re-ingesting the corpus.
        Signature: ``(query_text, source, top_k) -> list[dict]``.

    Returns
    -------
    list[QueryResult]
        One result per query in the dataset.
    """
    dataset = queries if queries is not None else load_dataset(cfg.dataset)
    top_k: int = cfg.get("top_k", 5)
    fuzzy_threshold: float = cfg.get("fuzzy_threshold", 0.75)
    fuzzy_limit: int = cfg.get("fuzzy_limit", 10)

    return [
        _eval_query(
            q,
            tools,
            top_k=top_k,
            fuzzy_threshold=fuzzy_threshold,
            fuzzy_limit=fuzzy_limit,
            semantic_fn=semantic_fn,
        )
        for q in dataset
    ]
