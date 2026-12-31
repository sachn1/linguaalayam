"""Tests for linguaalayam.normalisation."""

import pytest

from linguaalayam.normalisation import clean_headword, normalise_malayalam, strip_homograph_suffix


@pytest.mark.parametrize(
    ("old", "modern"),
    [
        ("അകമ്പടിക്കാരന്‍", "അകമ്പടിക്കാരൻ"),
        ("ഇല്ലിപ്പുട്ടില്‍", "ഇല്ലിപ്പുട്ടിൽ"),
        ("അകര്‍ശിത", "അകർശിത"),
    ],
)
def test_old_chillu_becomes_atomic_chillu(old, modern):
    """Consonant + virama + ZWJ rewrites to the atomic chillu code point."""
    assert normalise_malayalam(old) == modern


def test_split_vowel_signs_compose_under_nfc():
    """ൌ stored as െ + ൗ composes to the single code point."""
    assert normalise_malayalam("കലധൌതം") == "കലധൌതം"


def test_trailing_zwnj_is_dropped_but_interior_zwnj_is_kept():
    """Only joiners at the very end of the string are stray."""
    assert normalise_malayalam("അധോവാതം‌") == "അധോവാതം"
    assert normalise_malayalam("ക‌ക") == "ക‌ക"


def test_already_normal_text_is_unchanged():
    """Atomic chillu, Latin, and mixed text pass through untouched."""
    assert normalise_malayalam("അകമ്പടിക്കാരൻ") == "അകമ്പടിക്കാരൻ"
    assert normalise_malayalam("run") == "run"


def test_is_idempotent():
    """Normalising twice gives the same result as once."""
    once = normalise_malayalam("ഇവന്‍")
    assert normalise_malayalam(once) == once


@pytest.mark.parametrize(
    ("headword", "base"),
    [("പുഴ1", "പുഴ"), ("plump-2", "plump"), ("run", "run"), ("2024", "2024"), ("കലം12", "കലം")],
)
def test_strip_homograph_suffix(headword, base):
    """Trailing sense-group numbers go; digit-only headwords are kept."""
    assert strip_homograph_suffix(headword) == base


@pytest.mark.parametrize(
    ("headword", "clean"),
    [("Cat", "cat"), ("പുഴ2", "പുഴ"), ("Plump-2", "plump"), ("ഇവന്\u200d", "ഇവൻ"), (" run ", "run")],
)
def test_clean_headword(headword, clean):
    """Cleaning lowercases, normalises spelling, strips the homograph number and whitespace."""
    assert clean_headword(headword) == clean
