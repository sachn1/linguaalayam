"""Unit tests for linguaalayam.rag.manglish — the layer-neutral Varnam resolution core."""

from unittest.mock import MagicMock, patch

from linguaalayam.rag.manglish import resolve_manglish_candidates


def _result(headword: str, source: str = "datuk") -> dict:
    return {
        "headword": headword,
        "source": source,
        "entry_type": "DatukEntry",
        "embed_text": "",
        "data": {},
        "match_type": "exact",
        "score": 1.0,
    }


def test_skips_entirely_for_non_latin_query():
    tools = MagicMock()
    result = resolve_manglish_candidates("ഓടുക", tools)
    assert result.candidates == []
    assert result.varnam_had_results is False
    tools.exact_lookup.assert_not_called()


def test_varnam_candidates_validated_via_exact_or_lemma():
    tools = MagicMock()
    tools.exact_lookup.return_value = [_result("ഓടുക")]
    with patch("linguaalayam.transliteration.varnam.manglish_to_malayalam", return_value=["ഓടുക"]):
        result = resolve_manglish_candidates("oduka", tools)
    assert result.candidates == [("ഓടുക", [_result("ഓടുക")])]
    assert result.varnam_had_results is True
    tools.fuzzy_lookup.assert_not_called()


def test_falls_back_to_local_schemes_when_varnam_finds_nothing():
    tools = MagicMock()
    tools.exact_lookup.return_value = []
    tools.lemma_lookup.return_value = []
    with (
        patch("linguaalayam.transliteration.varnam.manglish_to_malayalam", return_value=[]),
        patch(
            "linguaalayam.rag.manglish.roman_to_malayalam_candidates",
            return_value=["ഓടുക"],
        ) as mock_local,
    ):
        tools.exact_lookup.return_value = [_result("ഓടുക")]
        result = resolve_manglish_candidates("oduka", tools)
    mock_local.assert_called_once_with("oduka")
    assert result.varnam_had_results is False
    assert result.candidates == [("ഓടുക", [_result("ഓടുക")])]


def test_skips_local_fallback_when_disabled():
    """try_local_fallback=False is what the web layer passes when already confident."""
    tools = MagicMock()
    with (
        patch("linguaalayam.transliteration.varnam.manglish_to_malayalam", return_value=[]),
        patch("linguaalayam.rag.manglish.roman_to_malayalam_candidates") as mock_local,
    ):
        result = resolve_manglish_candidates("oduka", tools, try_local_fallback=False)
    mock_local.assert_not_called()
    assert result.candidates == []


def test_no_validated_candidates_returns_empty():
    tools = MagicMock()
    tools.exact_lookup.return_value = []
    tools.lemma_lookup.return_value = []
    with patch("linguaalayam.transliteration.varnam.manglish_to_malayalam", return_value=["xyzzy"]):
        result = resolve_manglish_candidates("xyzzy", tools)
    assert result.candidates == []
    assert result.varnam_had_results is True
