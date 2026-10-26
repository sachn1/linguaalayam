"""Tests for eval/runner.py."""

import json
from unittest.mock import MagicMock, patch

import pytest
from omegaconf import OmegaConf

from linguaalayam.eval import run_eval
from linguaalayam.eval.dataset import EvalQuery
from linguaalayam.eval.metrics import QueryResult
from linguaalayam.eval.runner import _eval_query, _find_rank


@pytest.fixture(autouse=True)
def _no_live_varnam_calls():
    """_eval_query now also tries Manglish resolution for Latin-script queries —
    mock Varnam so these stay fast, deterministic unit tests, not live network calls."""
    with patch("linguaalayam.transliteration.varnam.manglish_to_malayalam", return_value=[]):
        yield


class TestFindRankHomographs:
    """_find_rank ignores homograph numbers on candidates."""

    def test_numbered_candidate_matches_base_form(self):
        """A candidate പുഴ2 counts as acceptable പുഴ."""
        assert _find_rank({"പുഴ"}, [{"headword": "വഴി"}, {"headword": "പുഴ2"}]) == 2


class TestFindRank:
    """_find_rank rank detection, case handling, and multi-answer acceptance."""

    def test_first_position(self):
        """Should return 1 when expected headword is first in the list."""
        candidates = [{"headword": "run"}, {"headword": "walk"}]
        assert _find_rank({"run"}, candidates) == 1

    def test_second_position(self):
        """Should return 2 when expected headword is second."""
        candidates = [{"headword": "walk"}, {"headword": "run"}]
        assert _find_rank({"run"}, candidates) == 2

    def test_miss_returns_none(self):
        """Should return None when expected headword is not present."""
        candidates = [{"headword": "walk"}]
        assert _find_rank({"run"}, candidates) is None

    def test_case_insensitive(self):
        """A differently-cased candidate headword still matches a lowercase acceptable set."""
        candidates = [{"headword": "Run"}]
        assert _find_rank({"run"}, candidates) == 1

    def test_empty_candidates(self):
        """Should return None for an empty candidate list."""
        assert _find_rank({"run"}, []) is None

    def test_accepts_any_headword_in_the_set(self):
        """Any headword in the acceptable set counts, not just one fixed answer."""
        candidates = [{"headword": "walk"}, {"headword": "jog"}]
        assert _find_rank({"run", "jog"}, candidates) == 2


class TestEvalQuery:
    """_eval_query single-query evaluation correctness."""

    def _make_tools(self, exact=None, fuzzy=None, semantic=None):
        """Build a mock DictionaryTools with preconfigured return values."""
        tools = MagicMock()
        tools.exact_lookup.return_value = exact or []
        tools.fuzzy_lookup.return_value = fuzzy or []
        tools.semantic_lookup.return_value = semantic or []
        return tools

    def test_hit_at_1_when_exact_match(self):
        """Exact match as first result should yield hit_at_1=True."""
        tools = self._make_tools(
            exact=[{"headword": "run", "match_type": "exact", "source": "olam_enml"}]
        )
        q = EvalQuery(query="run", expected_headword="run", intent="define")
        result = _eval_query(q, tools, top_k=5, fuzzy_threshold=0.3, fuzzy_limit=10)
        assert result.hit_at_1
        assert result.hit_at_k
        assert result.tool_attribution == "exact"

    def test_miss_when_no_results(self):
        """Empty candidate list should yield hit_at_1=False, tool_attribution=None."""
        tools = self._make_tools()
        q = EvalQuery(query="xyzzy", expected_headword="xyzzy", intent="define")
        result = _eval_query(q, tools, top_k=5, fuzzy_threshold=0.3, fuzzy_limit=10)
        assert not result.hit_at_1
        assert not result.hit_at_k
        assert result.tool_attribution is None
        assert result.reciprocal_rank == 0.0

    def test_latency_measured(self):
        """latency_ms should be non-negative."""
        tools = self._make_tools()
        q = EvalQuery(query="run", expected_headword="run", intent="define")
        result = _eval_query(q, tools, top_k=5, fuzzy_threshold=0.3, fuzzy_limit=10)
        assert result.latency_ms >= 0

    def test_extracted_headword_from_pattern(self):
        """Regex query understanding should extract 'run' from 'define run'."""
        tools = self._make_tools()
        q = EvalQuery(query="define run", expected_headword="run", intent="define")
        result = _eval_query(q, tools, top_k=5, fuzzy_threshold=0.3, fuzzy_limit=10)
        assert result.extracted_headword == "run"

    def test_second_rank_hit(self):
        """Expected headword at rank 2 should give reciprocal_rank=0.5."""
        tools = self._make_tools(
            exact=[{"headword": "walk", "match_type": "exact", "source": "olam_enml"}],
            semantic=[{"headword": "run", "match_type": "semantic", "source": "olam_enml"}],
        )
        q = EvalQuery(query="run", expected_headword="run", intent="define")
        result = _eval_query(q, tools, top_k=5, fuzzy_threshold=0.3, fuzzy_limit=10)
        assert result.hit_at_k
        assert result.reciprocal_rank == pytest.approx(0.5)

    def test_true_negative_hits_when_nothing_confident_found(self):
        """A true-negative query is correct when nothing confident comes back."""
        tools = self._make_tools(
            fuzzy=[
                {
                    "headword": "nearby",
                    "match_type": "fuzzy",
                    "score": 0.4,
                    "source": "olam_enml",
                }
            ]
        )
        q = EvalQuery(query="zibbernaut", expected_headword=None, intent="en_true_negative")
        result = _eval_query(q, tools, top_k=5, fuzzy_threshold=0.3, fuzzy_limit=10)
        assert result.hit_at_1
        assert result.hit_at_k
        assert result.reciprocal_rank == 1.0
        assert result.tool_attribution is None

    def test_true_negative_misses_when_a_confident_result_comes_back(self):
        """A true-negative query is wrong if the system confidently returns something anyway."""
        tools = self._make_tools(
            exact=[{"headword": "wrong", "match_type": "exact", "source": "olam_enml"}]
        )
        q = EvalQuery(query="zibbernaut", expected_headword=None, intent="en_true_negative")
        result = _eval_query(q, tools, top_k=5, fuzzy_threshold=0.3, fuzzy_limit=10)
        assert not result.hit_at_1
        assert not result.hit_at_k
        assert result.reciprocal_rank == 0.0

    def test_acceptable_headwords_counts_as_a_hit(self):
        """A real synonym listed in acceptable_headwords should count as correct too."""
        tools = self._make_tools(
            exact=[{"headword": "joy", "match_type": "exact", "source": "ekkurup"}]
        )
        q = EvalQuery(
            query="a pleasant feeling",
            expected_headword="happy",
            intent="en_semantic_no_overlap",
            acceptable_headwords=["joy", "delight"],
        )
        result = _eval_query(q, tools, top_k=5, fuzzy_threshold=0.3, fuzzy_limit=10)
        assert result.hit_at_1
        assert result.tool_attribution == "exact"

    def test_manglish_resolution_contributes_a_hit_when_direct_lookup_finds_nothing(self):
        """A Latin-script query that only Varnam resolves should still score as a hit —
        this is what distinguishes eval-retrieval from testing retrieval in a vacuum."""
        tools = self._make_tools()
        tools.exact_lookup.side_effect = lambda query, **_: (
            [{"headword": "ഓടുക", "match_type": "exact", "source": "datuk"}]
            if query == "ഓടുക"
            else []
        )
        with patch(
            "linguaalayam.transliteration.varnam.manglish_to_malayalam",
            return_value=["ഓടുക"],
        ):
            q = EvalQuery(query="oduka", expected_headword="ഓടുക", intent="ml_from_manglish")
            result = _eval_query(q, tools, top_k=5, fuzzy_threshold=0.3, fuzzy_limit=10)
        assert result.hit_at_1
        assert result.tool_attribution == "exact"

    def test_manglish_resolution_not_crowded_out_by_semantic_noise(self):
        """Regression: semantic_lookup on a bare Latin string returns nearest-neighbour
        noise with no real relevance — it must not fill top_k before a validated
        manglish candidate (exact/lemma-tier confidence) is even considered."""
        tools = self._make_tools(
            semantic=[
                {"headword": w, "match_type": "semantic", "source": "datuk", "score": 0.6}
                for w in ["junk1", "junk2", "junk3", "junk4", "junk5"]
            ]
        )
        tools.exact_lookup.side_effect = lambda query, **_: (
            [{"headword": "ഓടുക", "match_type": "exact", "source": "datuk"}]
            if query == "ഓടുക"
            else []
        )
        with patch(
            "linguaalayam.transliteration.varnam.manglish_to_malayalam",
            return_value=["ഓടുക"],
        ):
            q = EvalQuery(query="oduka", expected_headword="ഓടുക", intent="ml_from_manglish")
            result = _eval_query(q, tools, top_k=5, fuzzy_threshold=0.3, fuzzy_limit=10)
        assert result.hit_at_k


class TestRunEval:
    """run_eval end-to-end over a dataset file."""

    def test_returns_results_list(self, tmp_path):
        """run_eval should return one QueryResult per dataset query."""
        q = {"query": "run", "expected_headword": "run"}
        p = tmp_path / "q.jsonl"
        p.write_text(json.dumps(q), encoding="utf-8")

        tools = MagicMock()
        tools.exact_lookup.return_value = []
        tools.fuzzy_lookup.return_value = []
        tools.semantic_lookup.return_value = []

        cfg = OmegaConf.create(
            {"dataset": str(p), "top_k": 5, "fuzzy_threshold": 0.3, "fuzzy_limit": 10}
        )
        results = run_eval(tools, cfg)
        assert isinstance(results, list)
        assert len(results) == 1
        assert isinstance(results[0], QueryResult)
