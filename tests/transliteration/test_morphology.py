"""Tests for transliteration/morphology.py — mlmorph-backed analysis and lemma lookup."""

import pytest

from linguaalayam.transliteration import morphology
from linguaalayam.transliteration.morphology import analyse_word, get_lemma


class TestGetLemma:
    """get_lemma resolves inflected Malayalam surface forms to their dictionary root."""

    def test_inflected_verb_resolves_to_its_root(self):
        assert get_lemma("നിന്ദിക്കുന്നു") == "നിന്ദിക്കുക"

    def test_base_form_resolves_to_itself(self):
        assert get_lemma("നിന്ദിക്കുക") == "നിന്ദിക്കുക"

    def test_unrelated_similarly_spelled_word_has_a_different_lemma(self):
        """നന്ദിക്കുക ("to thank") must not resolve to the same root as
        നിന്ദിക്കുക ("to insult") despite the near-identical spelling — this is
        the whole basis for distinguishing genuine inflections from
        coincidental string-similarity matches in rag/tools.py."""
        assert get_lemma("നന്ദിക്കുക") != get_lemma("നിന്ദിക്കുക")

    def test_english_word_returns_none_not_itself(self):
        """Regression: mlmorph tags unsegmentable input as a foreign word
        (`run<fw>`), echoing the word back as its own "root" — that fallback
        must not be surfaced as a real lemma, or every English/OOV query
        would look like a trivial self-lemma match (see fuzzy_lookup in
        rag/tools.py, which would otherwise treat any identically-spelled
        fuzzy candidate as a confirmed relation and suppress everything else)."""
        assert get_lemma("run") is None
        assert get_lemma("house") is None

    def test_unanalysable_gibberish_returns_none(self):
        assert get_lemma("xyzzy") is None


class TestAnalyseWord:
    """analyse_word still returns human-readable labels for real Malayalam words."""

    def test_inflected_verb_has_a_label(self):
        labels = analyse_word("നിന്ദിക്കുന്നു")
        assert labels
        assert any("നിന്ദിക്കുക" in label for label in labels)


class TestChilluWords:
    """Words ending in an atomic chillu are analysed as typed, not as case-inflected forms."""

    def test_word_ending_in_chillu_n_is_not_labelled_dative(self):
        """A proper noun ending in ൻ keeps its plain noun labels."""
        assert analyse_word("രാമൻ") == ["noun", "proper noun"]

    def test_pronoun_ending_in_chillu_n_is_not_labelled_dative(self):
        """A pronoun ending in ൻ gets no dative label."""
        assert analyse_word("അവൻ") == ["pronoun"]

    def test_chillu_l_headword_resolves_to_itself(self):
        """A base noun ending in ൽ is its own lemma."""
        assert get_lemma("പകൽ") == "പകൽ"

    def test_chillu_l_word_that_was_unanalysable_is_now_analysed(self):
        """A word ending in ൾ that the old rewrite made unanalysable now gets an analysis."""
        assert analyse_word("മകൾ") is not None

    def test_legacy_zwj_spelling_matches_the_atomic_chillu(self):
        """The old consonant-virama-ZWJ spelling resolves to the atomic chillu lemma."""
        assert get_lemma("അവന്\u200d") == "അവൻ"


_PINNED_ANALYSES = [
    ("അവൻ", [("അവൻ<prn>", 126), ("അ<dem>അവൻ<prn>", 242)], ["pronoun"]),
    ("ഇടി", [("ഇടി<n>", 117), ("ഇ<dem>അടി<n>", 233)], ["noun"]),
    ("രാമൻ", [("രാമൻ<n>", 119), ("രാമൻ<np>", 128)], ["noun", "proper noun"]),
    ("അവന്", [("അവൻ<prn><dative>", 165)], ["dative pronoun of അവൻ"]),
    ("നിന്ദിക്കുന്നു", [("നിന്ദിക്കുക<v><present>", 188)], ["present verb of നിന്ദിക്കുക"]),
    ("ബാധിത", [("ബാധിതം<sanskrit><adj>", 180)], ["adjective, related to ബാധിതം"]),
    ("ഒന്നാം", [("ഒന്ന്<ones><cardinal><ordinal>", 232)], ["numeral, related to ഒന്ന്"]),
    ("അവൾ", [("അവൾ<prn>", 126), ("അവൾ<prn>", 130)], ["pronoun"]),
    ("ഊ", [("ഊ<fw>", 110)], None),
    ("മണി", [("മണി<eng>", 120)], None),
    ("മഴക്കാലം", [("മഴ<n><adj>കാലം<n>", 265)], None),
    ("എപ്പോഴും", [("എപ്പോഴ്<qn>ഉം<cnj>", 243)], None),
    ("അത്യുത്തമം", [("അ<dem>അത്യുത്തമം<n>", 247)], None),
    ("xyz", [("xyz<unknowntag>", 100)], None),
    ("xyz", [], None),
]


@pytest.mark.parametrize(("word", "analyses", "expected"), _PINNED_ANALYSES)
def test_labels_for_pinned_mlmorph_output(monkeypatch, word, analyses, expected):
    """Pinned mlmorph analysis strings map to the expected labels whatever the library version."""
    monkeypatch.setattr(morphology, "_analyse", lambda _word: tuple(analyses) or None)
    assert analyse_word(word) == expected


_LIVE_WORDS = [
    "അവൻ", "അവൾ", "അവർ", "ഇവൻ", "അത്", "രാമൻ", "ഇടി", "ഊ", "മണി", "ഡോളർ", "ബാധിത",
    "ഒന്നാം", "എപ്പോഴും", "നിന്ദിക്കുന്നു", "അവന്", "അവനെ", "മഴക്കാലം", "കാലജ്ഞൻ",
    "ഓടി", "പുഴ", "മകൾ", "പകൽ", "അത്യുത്തമം", "അസൂക്ഷ്മം", "run", "house", "xyzzy",
]  # fmt: skip

_ALLOWED_POS_WORDS = set(morphology._POS.values())
_FORBIDDEN_RAW_TAGS = ("<", ">", "prn", "dem", "fw", "eng", "sanskrit", " np", "cnj", "postp")


@pytest.mark.parametrize("word", _LIVE_WORDS)
def test_live_labels_never_leak_raw_tags(word):
    """No label for a real word contains an mlmorph tag, and each names a known part of speech."""
    for label in analyse_word(word) or []:
        assert not any(tag in label for tag in _FORBIDDEN_RAW_TAGS), label
        assert any(pos in label for pos in _ALLOWED_POS_WORDS), label


@pytest.mark.parametrize(
    ("word", "expected"),
    [
        ("അവൻ", ["pronoun"]),
        ("അവൾ", ["pronoun"]),
        ("അവർ", ["pronoun"]),
        ("ഇടി", ["noun"]),
        ("അത്യുത്തമം", ["noun"]),
        ("രാമൻ", ["noun", "proper noun"]),
        ("അവന്", ["dative pronoun of അവൻ"]),
        ("നിന്ദിക്കുന്നു", ["present verb of നിന്ദിക്കുക"]),
    ],
)
def test_live_labels_for_common_words(word, expected):
    """Common pronouns, names and inflections get exactly the expected labels from real mlmorph."""
    assert analyse_word(word) == expected


@pytest.mark.parametrize("word", ["ഊ", "മഴക്കാലം", "കാലജ്ഞൻ", "എപ്പോഴും", "run", "xyzzy"])
def test_live_unreliable_words_get_no_label(word):
    """Words mlmorph can only explain as a compound, a foreign word or nothing get no label."""
    assert analyse_word(word) is None


def test_labels_are_deduplicated_and_keep_mlmorph_order(monkeypatch):
    """Two analyses with the same label produce it once, in the order mlmorph ranked them."""
    analyses = (("മകൾ<n>", 100), ("മകൾ<np>", 110), ("മകൾ<n>", 120))
    monkeypatch.setattr(morphology, "_analyse", lambda _word: analyses)
    assert analyse_word("മകൾ") == ["noun", "proper noun"]
