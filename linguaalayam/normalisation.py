"""Malayalam text normalisation — one canonical spelling for matching across corpora and queries."""

import re
import unicodedata

_VIRAMA = "്"
_ZWJ = "‍"

_OLD_CHILLU = {
    "ണ": "ൺ",
    "ന": "ൻ",
    "ര": "ർ",
    "ല": "ൽ",
    "ള": "ൾ",
    "ക": "ൿ",
}
_OLD_CHILLU_RE = re.compile(f"([{''.join(_OLD_CHILLU)}]){_VIRAMA}{_ZWJ}")
_TRAILING_JOINERS_RE = re.compile(r"[‌‍]+$")

HOMOGRAPH_SUFFIX_PATTERN = r"-?[0-9]+$"
_HOMOGRAPH_SUFFIX_RE = re.compile(HOMOGRAPH_SUFFIX_PATTERN)


def normalise_malayalam(text: str) -> str:
    """Return `text` in canonical Unicode form for Malayalam matching.

    Applies NFC, rewrites pre-Unicode-5.1 chillu sequences (consonant + virama + ZWJ)
    to their atomic chillu code points, and drops stray zero-width joiners at the end
    of the string. Non-Malayalam text passes through unchanged apart from NFC.

    Parameters
    ----------
    text : str
        Headword, definition, or user query.

    Returns
    -------
    str
        The normalised string.
    """
    text = unicodedata.normalize("NFC", text)
    text = _OLD_CHILLU_RE.sub(lambda m: _OLD_CHILLU[m.group(1)], text)
    return _TRAILING_JOINERS_RE.sub("", text)


def strip_homograph_suffix(headword: str) -> str:
    """Return `headword` without the trailing sense-group number the corpora append.

    Datuk numbers homographs (``പുഴ1``, ``പുഴ2``) and Ekkurup/Olam use a hyphen
    (``plump-2``); the number is never part of what a user types. A headword that
    is only digits is returned unchanged.

    Parameters
    ----------
    headword : str
        A stored headword, numbered or not.

    Returns
    -------
    str
        The headword without its trailing number.
    """
    stripped = _HOMOGRAPH_SUFFIX_RE.sub("", headword)
    return stripped or headword


def clean_headword(headword: str) -> str:
    """Return the form of `headword` used for matching: normalised, number-free, lowercase.

    Parameters
    ----------
    headword : str
        A stored headword or a user query.

    Returns
    -------
    str
        ``പുഴ1`` and ``പുഴ2`` both give ``പുഴ``; ``Cat`` gives ``cat``.
    """
    return strip_homograph_suffix(normalise_malayalam(headword.strip())).lower()
