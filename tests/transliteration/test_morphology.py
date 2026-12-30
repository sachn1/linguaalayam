"""Tests for transliteration/morphology.py — mlmorph-backed analysis and lemma lookup."""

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
        labels = analyse_word("അവൻ")
        assert labels and not any("dative" in label for label in labels)

    def test_chillu_l_headword_resolves_to_itself(self):
        """A base noun ending in ൽ is its own lemma."""
        assert get_lemma("പകൽ") == "പകൽ"

    def test_chillu_l_word_that_was_unanalysable_is_now_analysed(self):
        """A word ending in ൾ that the old rewrite made unanalysable now gets an analysis."""
        assert analyse_word("മകൾ") is not None

    def test_legacy_zwj_spelling_matches_the_atomic_chillu(self):
        """The old consonant-virama-ZWJ spelling resolves to the atomic chillu lemma."""
        assert get_lemma("അവന്\u200d") == "അവൻ"
