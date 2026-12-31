"""Core Manglish/Varnam resolution — reused by both the web layer and the eval harness.

Deliberately has no FastAPI/web dependency (unlike api/web/manglish.py's
resolve_manglish, which wraps this with request-scoped analytics logging and
confidence-gating) so it can be called directly from anywhere that needs to
know what the production Manglish path would actually find — including
eval-retrieval, which otherwise never exercises Varnam at all.
"""

from dataclasses import dataclass, field

from linguaalayam.rag.tools import DictionaryTools
from linguaalayam.transliteration import is_latin_script, roman_to_malayalam_candidates


@dataclass
class ManglishCandidates:
    """Result of trying to resolve a query as Manglish."""

    candidates: list[tuple[str, list[dict]]] = field(default_factory=list)
    varnam_had_results: bool = False


def resolve_manglish_candidates(
    query: str,
    tools: DictionaryTools,
    src: str | list[str] | None = None,
    *,
    try_local_fallback: bool = True,
) -> ManglishCandidates:
    """Try Varnam (falling back to local transliteration schemes) to resolve
    a Latin-script query as informal Manglish.

    Candidates are validated via exact/lemma lookup only (never fuzzy —
    fuzzy-matching a fabricated candidate spelling only tells you something
    resembles it, not that the candidate itself is real).

    Parameters
    ----------
    query : str
        The query to try resolving as Manglish.
    tools : DictionaryTools
        Retrieval tools backed by a live database session.
    src : str or list[str] or None
        Corpus filter, as accepted by ``DictionaryTools`` methods.
    try_local_fallback : bool, optional
        Whether to try local transliteration schemes when Varnam finds
        nothing, by default True. The web layer passes False when a
        confident result already exists for the query, to avoid noisy
        suggestions from a weaker fallback scheme when there's nothing left
        to gain from them.

    Returns
    -------
    ManglishCandidates
        ``candidates``: ``(candidate, entries)`` pairs for every candidate
        that validated against a real headword, ranked by Varnam/scheme
        priority — empty if the query isn't Latin script or nothing
        validated. ``varnam_had_results``: whether Varnam itself (not the
        local-scheme fallback) returned anything, for callers that want to
        distinguish the two without a second network call.
    """
    if not is_latin_script(query):
        return ManglishCandidates()

    from linguaalayam.transliteration.varnam import manglish_to_malayalam  # lazy import

    manglish_query = query.lower()
    ml_candidates = manglish_to_malayalam(manglish_query)
    varnam_had_results = bool(ml_candidates)
    if not ml_candidates and try_local_fallback:
        ml_candidates = roman_to_malayalam_candidates(manglish_query)

    candidates_with_entries: list[tuple[str, list[dict]]] = []
    for ml_candidate in ml_candidates:
        candidate_results = tools.exact_lookup(ml_candidate, source=src) or tools.lemma_lookup(
            ml_candidate, source=src
        )
        if candidate_results:
            candidates_with_entries.append((ml_candidate, candidate_results))

    return ManglishCandidates(candidates_with_entries, varnam_had_results)
