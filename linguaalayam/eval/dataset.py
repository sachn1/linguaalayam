"""Eval dataset loader — reads JSONL files of (query, expected_headword) pairs."""

import json
from dataclasses import dataclass
from pathlib import Path

BLOCKED_INTENTS = frozenset(
    {
        "en_from_ml_exact",
        "en_from_ml_semantic",
        "en_from_manglish",
    }
)
"""Intents whose expected answer needs an ML→EN dictionary (Gundert), not yet ingested."""


@dataclass
class EvalQuery:
    """A single labelled evaluation query.

    Attributes
    ----------
    query : str
        The natural-language query string as the user would type it.
    expected_headword : str or None
        The canonical dictionary headword that a correct retrieval should
        surface, or ``None`` for a true-negative query — one with no correct
        answer in any corpus, where a correct retrieval is confidently
        finding nothing. Used for reporting even when other answers are
        also acceptable (see ``acceptable_headwords``).
    intent : str
        Query intent label (e.g. ``"define"``, ``"translate"``).
    source : str or None
        Optional corpus filter to restrict retrieval to a single source.
    acceptable_headwords : list[str] or None
        Additional headwords that should also count as correct — e.g. real
        synonyms of ``expected_headword`` that a genuinely good retrieval
        could equally surface. ``None`` means only ``expected_headword``
        counts; this is the default for every mechanically-generated intent,
        which has exactly one real answer by construction.
    """

    query: str
    expected_headword: str | None
    intent: str
    source: str | None = None
    acceptable_headwords: list[str] | None = None


def load_dataset(path: str | Path, include_blocked: bool = False) -> list[EvalQuery]:
    """Load an evaluation dataset from a JSONL file.

    Each line must contain a JSON object with at minimum ``query`` and
    ``expected_headword`` keys. ``intent`` defaults to ``"define"`` and
    ``source`` defaults to ``None`` when absent.

    Parameters
    ----------
    path : str or Path
        Path to the JSONL file.
    include_blocked : bool
        When false (the default), queries whose intent is in ``BLOCKED_INTENTS``
        are skipped — they can't be answered until the ML→EN dictionary is ingested.

    Returns
    -------
    list[EvalQuery]
        Parsed evaluation queries in file order.

    Raises
    ------
    FileNotFoundError
        If the file does not exist at ``path``.
    ValueError
        If any line contains malformed JSON.
    """
    p = Path(path)
    if not p.exists():
        raise FileNotFoundError(
            f"Eval dataset not found: {p}\n"
            "Generate one or use the seed set at data/eval/queries.jsonl"
        )

    queries = []
    for i, line in enumerate(p.read_text().splitlines(), 1):
        line = line.strip()
        if not line:
            continue
        try:
            data = json.loads(line)
        except json.JSONDecodeError as e:
            raise ValueError(f"Invalid JSON at line {i} of {p}: {e}") from e

        intent = data.get("intent", "define")
        if intent in BLOCKED_INTENTS and not include_blocked:
            continue

        queries.append(
            EvalQuery(
                query=data["query"],
                expected_headword=data["expected_headword"],
                intent=intent,
                source=data.get("source"),
                acceptable_headwords=data.get("acceptable_headwords"),
            )
        )

    return queries
