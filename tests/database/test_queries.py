"""Tests for batch_insert and get_ingested_headwords in database/queries.py."""

from sqlalchemy import select

from linguaalayam.database.queries import (
    batch_insert,
    exact_search,
    get_ingested_headwords,
    levenshtein_search,
)
from linguaalayam.database.session import get_session
from linguaalayam.models.entries import OlamEntry
from linguaalayam.models.orm import DictionaryEntry, HeadwordLookup


def _entry(headword: str = "run") -> OlamEntry:
    """Return a minimal OlamEntry for the given headword."""
    return OlamEntry(headword=headword, definitions=[("v", "ഓടുക")])


def _vector() -> list[float]:
    """Return a fixed 4-dimensional test vector."""
    return [0.1, 0.2, 0.3, 0.4]


class TestBatchInsert:
    """batch_insert correctness and idempotency."""

    def test_inserts_entries(self, session_factory):
        """Two distinct entries should both appear in the table."""
        with get_session(session_factory) as session:
            batch_insert(session, [_entry("run"), _entry("walk")], [_vector(), _vector()])

        with get_session(session_factory) as session:
            assert session.query(DictionaryEntry).count() == 2

    def test_stores_correct_headword(self, session_factory):
        """Inserted row should carry the expected headword."""
        with get_session(session_factory) as session:
            batch_insert(session, [_entry("serendipity")], [_vector()])

        with get_session(session_factory) as session:
            assert session.query(DictionaryEntry).first().headword == "serendipity"

    def test_stores_correct_source(self, session_factory):
        """Inserted row should carry source='olam_enml'."""
        with get_session(session_factory) as session:
            batch_insert(session, [_entry()], [_vector()])

        with get_session(session_factory) as session:
            assert session.query(DictionaryEntry).first().source == "olam_enml"

    def test_stores_correct_entry_type(self, session_factory):
        """Inserted row should store the class name as entry_type."""
        with get_session(session_factory) as session:
            batch_insert(session, [_entry()], [_vector()])

        with get_session(session_factory) as session:
            assert session.query(DictionaryEntry).first().entry_type == "OlamEntry"

    def test_idempotent_on_duplicate(self, session_factory):
        """Inserting the same entry twice should leave exactly one row."""
        with get_session(session_factory) as session:
            batch_insert(session, [_entry("run")], [_vector()])
        with get_session(session_factory) as session:
            batch_insert(session, [_entry("run")], [_vector()])

        with get_session(session_factory) as session:
            assert session.query(DictionaryEntry).count() == 1

    def test_empty_batch_does_not_raise(self, session_factory):
        """Calling batch_insert with empty lists should be a no-op."""
        with get_session(session_factory) as session:
            batch_insert(session, [], [])


class TestGetIngestedHeadwords:
    """get_ingested_headwords correctness and source filtering."""

    def test_returns_empty_when_no_entries(self, session_factory):
        """Should return an empty set when the table is empty."""
        with get_session(session_factory) as session:
            assert get_ingested_headwords(session, "olam_enml") == set()

    def test_returns_headwords_for_source(self, session_factory):
        """Should return all headwords for the requested source."""
        with get_session(session_factory) as session:
            batch_insert(session, [_entry("run"), _entry("walk")], [_vector(), _vector()])

        with get_session(session_factory) as session:
            assert get_ingested_headwords(session, "olam_enml") == {"run", "walk"}

    def test_filters_by_source(self, session_factory):
        """Should exclude headwords from other sources."""
        enml_entry = _entry("run")
        datuk_entry = OlamEntry(headword="ഓടുക", definitions=[("v", "test")], source="datuk")

        with get_session(session_factory) as session:
            batch_insert(session, [enml_entry, datuk_entry], [_vector(), _vector()])

        with get_session(session_factory) as session:
            result = get_ingested_headwords(session, "olam_enml")
        assert "run" in result
        assert "ഓടുക" not in result

    def test_returns_set(self, session_factory):
        """Return type should always be a set."""
        with get_session(session_factory) as session:
            assert isinstance(get_ingested_headwords(session, "olam_enml"), set)


class TestHeadwordClean:
    """The headword_lookup side table is filled on insert and drives matching."""

    @staticmethod
    def _lookups(session):
        """Return (headword, headword_clean) pairs from the side table."""
        return session.execute(
            select(DictionaryEntry.headword, HeadwordLookup.headword_clean).join(
                HeadwordLookup, HeadwordLookup.entry_id == DictionaryEntry.id
            )
        ).all()

    def test_batch_insert_stores_lowercase_clean_headword(self, session_factory):
        """A capitalised headword is stored lowercase in the side table."""
        with get_session(session_factory) as session:
            batch_insert(session, [_entry("Cat")], [_vector()])

        with get_session(session_factory) as session:
            assert self._lookups(session) == [("Cat", "cat")]

    def test_batch_insert_strips_homograph_number(self, session_factory):
        """A numbered homograph keeps its number in the entry but not in the side table."""
        with get_session(session_factory) as session:
            batch_insert(session, [_entry("plump-2")], [_vector()])

        with get_session(session_factory) as session:
            assert self._lookups(session) == [("plump-2", "plump")]

    def test_batch_insert_does_not_duplicate_lookup_rows_on_reingest(self, session_factory):
        """Ingesting the same entry twice leaves one entry and one side-table row."""
        for _ in range(2):
            with get_session(session_factory) as session:
                batch_insert(session, [_entry("Cat")], [_vector()])

        with get_session(session_factory) as session:
            assert session.query(DictionaryEntry).count() == 1
            assert session.query(HeadwordLookup).count() == 1

    def test_batch_insert_adds_a_missing_lookup_row_for_an_existing_entry(self, session_factory):
        """An entry that has no side-table row gets one the next time it is ingested."""
        with get_session(session_factory) as session:
            session.add(
                DictionaryEntry(
                    source="olam_enml",
                    entry_type="OlamEntry",
                    headword="പുഴ1",
                    embed_text="x",
                    data={},
                )
            )

        with get_session(session_factory) as session:
            assert self._lookups(session) == []
            batch_insert(session, [_entry("പുഴ1")], [_vector()])

        with get_session(session_factory) as session:
            assert self._lookups(session) == [("പുഴ1", "പുഴ")]

    def test_exact_search_without_number_finds_every_homograph(self, session_factory):
        """Searching പുഴ returns പുഴ1 and പുഴ2 but not an unrelated headword."""
        with get_session(session_factory) as session:
            batch_insert(session, [_entry("പുഴ1"), _entry("പുഴ2"), _entry("പുഴു")], [_vector()] * 3)

        with get_session(session_factory) as session:
            found = {e.headword for e in exact_search(session, "പുഴ")}
        assert found == {"പുഴ1", "പുഴ2"}

    def test_exact_search_with_number_finds_only_that_homograph(self, session_factory):
        """Searching പുഴ2 returns only പുഴ2."""
        with get_session(session_factory) as session:
            batch_insert(session, [_entry("പുഴ1"), _entry("പുഴ2")], [_vector()] * 2)

        with get_session(session_factory) as session:
            found = {e.headword for e in exact_search(session, "പുഴ2")}
        assert found == {"പുഴ2"}

    def test_exact_search_ignores_case(self, session_factory):
        """Searching cat finds the capitalised headword Cat."""
        with get_session(session_factory) as session:
            batch_insert(session, [_entry("Cat")], [_vector()])

        with get_session(session_factory) as session:
            assert [e.headword for e in exact_search(session, "cat")] == ["Cat"]

    def test_exact_search_accepts_legacy_chillu_spelling(self, session_factory):
        """A query typed with consonant + virama + ZWJ finds the atomic-chillu headword."""
        with get_session(session_factory) as session:
            batch_insert(session, [_entry("ഇവൻ")], [_vector()])

        with get_session(session_factory) as session:
            assert [e.headword for e in exact_search(session, "ഇവന്\u200d")] == ["ഇവൻ"]

    def test_levenshtein_fallback_matches_clean_headword(self, session_factory):
        """The non-Postgres fallback matches a mixed-case query against the clean headword."""
        with get_session(session_factory) as session:
            batch_insert(session, [_entry("Cat")], [_vector()])

        with get_session(session_factory) as session:
            assert [e.headword for e, _ in levenshtein_search(session, "CAT")] == ["Cat"]
