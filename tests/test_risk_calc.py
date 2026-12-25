# Basic tests for the risk calculator. Run with:  python -m pytest
import os
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from risk_calc import check_value, get_rating, get_score  # noqa: E402


def test_score_is_likelihood_times_impact():
    assert get_score(4, 5) == 20


def test_rating_bands():
    assert get_rating(25) == "High"
    assert get_rating(15) == "High"
    assert get_rating(14) == "Medium"
    assert get_rating(8) == "Medium"
    assert get_rating(7) == "Low"


def test_rejects_out_of_range_scores():
    with pytest.raises(ValueError):
        check_value("7", "impact", "R9")


def test_rejects_non_numbers():
    with pytest.raises(ValueError):
        check_value("high", "impact", "R9")
