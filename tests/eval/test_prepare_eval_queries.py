"""Unit tests for linguaalayam.eval.prepare_eval_queries's pure (non-DB) functions."""

import json
from unittest.mock import patch

from linguaalayam.eval.prepare_eval_queries import (
    _load_hand_curated,
    gen_en_from_en_semantic,
    gen_ml_from_inflected,
    gen_ml_from_ml_semantic,
    gen_ml_from_varnam_manglish,
)


class TestLoadHandCurated:
    """_load_hand_curated's file-merge behaviour."""

    def test_missing_file_returns_empty_list(self, tmp_path):
        assert _load_hand_curated(tmp_path / "does_not_exist.jsonl") == []

    def test_loads_records_from_a_real_file(self, tmp_path):
        path = tmp_path / "hand_curated.jsonl"
        records = [
            {"query": "a", "expected_headword": "b", "intent": "x_true_negative", "source": None},
            {
                "query": "c",
                "expected_headword": "d",
                "intent": "x_semantic_no_overlap",
                "source": "s",
            },
        ]
        path.write_text("\n".join(json.dumps(r) for r in records) + "\n", encoding="utf-8")
        assert _load_hand_curated(path) == records

    def test_skips_blank_lines(self, tmp_path):
        path = tmp_path / "hand_curated.jsonl"
        line = '{"query": "a", "expected_headword": "b", "intent": "x", "source": null}'
        path.write_text(f"{line}\n\n")
        assert len(_load_hand_curated(path)) == 1


class TestGenMlFromInflected:
    """gen_ml_from_inflected's real-verb filtering and <past>-only generation."""

    def test_generates_a_real_inflected_form_for_a_known_verb(self):
        entries = [{"headword": "ഓടുക", "embed_text": ""}]
        records = gen_ml_from_inflected(entries, n=5)
        assert records == [
            {
                "query": "ഓടി",
                "expected_headword": "ഓടുക",
                "intent": "ml_from_inflected",
                "source": None,
            }
        ]

    def test_skips_non_verb_headwords(self):
        entries = [{"headword": "സന്തോഷം", "embed_text": ""}]
        assert gen_ml_from_inflected(entries, n=5) == []

    def test_stops_at_n(self):
        entries = [{"headword": w, "embed_text": ""} for w in ["ഓടുക", "എഴുതുക", "ഇരിക്കുക"]]
        records = gen_ml_from_inflected(entries, n=1)
        assert len(records) == 1


class TestGenMlFromMlSemantic:
    """gen_ml_from_ml_semantic's self-collision handling."""

    def test_no_acceptable_headwords_when_definition_isnt_a_real_headword(self):
        entries = [{"headword": "അകം", "embed_text": "[നാ.] ഒരു വിശദീകരണം"}]
        records = gen_ml_from_ml_semantic(entries, datuk_hw_set=set(), n=5)
        assert "acceptable_headwords" not in records[0]

    def test_adds_acceptable_headword_when_definition_is_itself_a_real_headword(self):
        entries = [{"headword": "സന്തോഷം", "embed_text": "[നാ.] ആഹ്ലാദം"}]
        records = gen_ml_from_ml_semantic(entries, datuk_hw_set={"ആഹ്ലാദം"}, n=5)
        assert records[0]["acceptable_headwords"] == ["ആഹ്ലാദം"]


class TestGenEnFromEnSemantic:
    """gen_en_from_en_semantic's self-collision handling."""

    def test_no_acceptable_headwords_when_synonym_isnt_a_real_headword(self):
        entries = [{"headword": "happy", "embed_text": "[adjective] en: joyfulish"}]
        records = gen_en_from_en_semantic(entries, en_hw_set=set(), n=5)
        assert "acceptable_headwords" not in records[0]

    def test_adds_acceptable_headword_when_synonym_is_itself_a_real_headword(self):
        entries = [{"headword": "happy", "embed_text": "[adjective] en: joyful"}]
        records = gen_en_from_en_semantic(entries, en_hw_set={"joyful"}, n=5)
        assert records[0]["acceptable_headwords"] == ["joyful"]


class TestGenMlFromVarnamManglish:
    """gen_ml_from_varnam_manglish's round-trip self-validation against Varnam."""

    def test_kept_when_varnam_resolves_back_to_the_original_headword(self):
        entries = [{"headword": "ഓടുക", "embed_text": ""}]
        with patch(
            "linguaalayam.transliteration.varnam.manglish_to_malayalam",
            return_value=["ഓടുക", "ഒറ്റുക"],
        ):
            records = gen_ml_from_varnam_manglish(entries, datuk_hw_set=set(), n=5)
        assert len(records) == 1
        assert records[0]["expected_headword"] == "ഓടുക"
        assert records[0]["intent"] == "ml_from_varnam_manglish"

    def test_discarded_when_varnam_never_resolves_back_to_the_original(self):
        entries = [{"headword": "ഓടുക", "embed_text": ""}]
        with patch(
            "linguaalayam.transliteration.varnam.manglish_to_malayalam",
            return_value=["ഒറ്റുക", "ഓട്ടുകമ്പനി"],
        ):
            records = gen_ml_from_varnam_manglish(entries, datuk_hw_set=set(), n=5)
        assert records == []

    def test_other_real_headword_candidates_become_acceptable_alternatives(self):
        entries = [{"headword": "ഓടുക", "embed_text": ""}]
        with patch(
            "linguaalayam.transliteration.varnam.manglish_to_malayalam",
            return_value=["ഓടുക", "ഒറ്റുക", "not-a-real-word"],
        ):
            records = gen_ml_from_varnam_manglish(entries, datuk_hw_set={"ഒറ്റുക"}, n=5)
        assert records[0]["acceptable_headwords"] == ["ഒറ്റുക"]
