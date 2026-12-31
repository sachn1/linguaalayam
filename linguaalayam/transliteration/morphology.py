"""Morphological analysis for Malayalam words using mlmorph."""

import re
from functools import lru_cache

from mlmorph import Analyser

_analyser = None

_POS = {
    "n": "noun",
    "np": "proper noun",
    "v": "verb",
    "adj": "adjective",
    "adv": "adverb",
    "prn": "pronoun",
    "cnj": "conjunction",
    "postp": "postposition",
    "ij": "interjection",
    "qn": "quantifier",
    "num": "numeral",
    "ones": "numeral",
    "tens": "numeral",
    "hundreds": "numeral",
    "thousands": "numeral",
}

_ORIGIN_TAGS = frozenset({"sanskrit"})

_FEATURES = {
    "past": "past",
    "present": "present",
    "future": "future",
    "pl": "plural",
    "sg": "singular",
    "locative": "locative",
    "genitive": "genitive",
    "dative": "dative",
    "accusative": "accusative",
    "instrumental": "instrumental",
    "vocative": "vocative",
    "nominative": "nominative",
    "cvb-adv-part-past": "past participle",
    "cvb-adv-part-absolute": "converb",
    "causative-voice": "causative",
    "root": "root",
}

_TAG_RE = re.compile(r"<([^>]+)>")
_TAG_SPLIT_RE = re.compile(r"<[^>]*>")


def _get_analyser():
    """Return the module-level mlmorph Analyser singleton, creating it on first call."""
    global _analyser
    if _analyser is None:
        _analyser = Analyser()
    return _analyser


@lru_cache(maxsize=4096)
def _analyse(word: str) -> tuple[tuple[str, int], ...] | None:
    """Return the raw mlmorph FST analyses for `word` as (analysis, weight) pairs, or None."""
    try:
        results = _get_analyser().analyse(word)
    except Exception:
        return None
    return tuple(results) if results else None


def _stems(analysis: str) -> list[str]:
    """Return the root segments of an analysis string, in order."""
    return [part for part in _TAG_SPLIT_RE.split(analysis) if part.strip()]


def _display_tags(analysis: str) -> list[str]:
    """Return an analysis's tags without origin markers such as ``sanskrit``."""
    return [tag for tag in _TAG_RE.findall(analysis) if tag not in _ORIGIN_TAGS]


def _is_reliable(analysis: str) -> bool:
    """Return whether an analysis is a single stem with a part of speech we can name.

    Multi-part analyses (``അ<dem>അടി<n>`` for ഇടി), the foreign-word fallback and tags
    we have not verified (``eng``) are left out rather than shown to learners.
    """
    tags = _display_tags(analysis)
    return len(_stems(analysis)) == 1 and bool(tags) and tags[0] in _POS


def analyse_word(word: str) -> list[str] | None:
    """Return human-readable morphological labels for a Malayalam word, or None.

    Only single-stem analyses with a known part of speech are labelled, so a word
    mlmorph can only explain as a compound or an unverified tag gets no label.
    """
    results = _analyse(word)
    if not results:
        return None

    labels: list[str] = []
    seen: set[str] = set()

    for analysis, _ in results:
        if not _is_reliable(analysis):
            continue
        tags = _display_tags(analysis)
        raw_root = analysis.split("<")[0].strip()
        pos_label = _POS[tags[0]]

        features = [_FEATURES[t] for t in tags[1:] if t in _FEATURES]
        root_differs = bool(raw_root and raw_root != word)

        if not features:
            label = f"{pos_label}, related to {raw_root}" if root_differs else pos_label
        else:
            main = features[0]
            label = f"{main} {pos_label} of {raw_root}" if root_differs else f"{main} {pos_label}"

        if label not in seen:
            seen.add(label)
            labels.append(label)

    return labels if labels else None


def get_lemma(word: str) -> str | None:
    """Return mlmorph's dictionary root/lemma for `word`, or None if unanalysable.

    Used to relate an inflected surface form (e.g. നിന്ദിക്കുന്നു) back to the
    dictionary headword it inflects (നിന്ദിക്കുക), for search ranking — string
    similarity alone can't distinguish that from an unrelated but similarly
    spelled word. Picks the lowest-weight (most likely) FST analysis when a
    word has several. Returns None for loanwords, English, or other words
    mlmorph can't segment.

    mlmorph tags input it can't segment as a foreign word (``run<fw>``),
    echoing the word back as its own "root" as a fallback rather than a real
    analysis — those are excluded, otherwise every English/OOV query would
    look like a trivial self-lemma and wrongly read as a confirmed relation
    to any identically-spelled fuzzy candidate (see fuzzy_lookup/lemma_lookup
    in rag/tools.py).
    """
    results = _analyse(word)
    if not results:
        return None
    real = [r for r in results if not r[0].endswith("<fw>")]
    if not real:
        return None
    raw_root = min(real, key=lambda r: r[1])[0].split("<")[0].strip()
    return raw_root or None
