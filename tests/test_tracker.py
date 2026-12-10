import sys
from datetime import date
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import tracker


def test_add_and_total():
    e = []
    tracker.add_expense(e, 100, "Їжа", when=date(2026, 1, 5))
    tracker.add_expense(e, 50.5, "транспорт", when=date(2026, 1, 6))
    assert tracker.total(e) == 150.5
    assert e[0]["category"] == "їжа"


def test_invalid_amount():
    with pytest.raises(ValueError):
        tracker.add_expense([], 0, "їжа")


def test_empty_category():
    with pytest.raises(ValueError):
        tracker.add_expense([], 10, "  ")


def test_by_category_sorted():
    e = []
    tracker.add_expense(e, 10, "а")
    tracker.add_expense(e, 30, "б")
    tracker.add_expense(e, 5, "а")
    assert list(tracker.by_category(e).items()) == [("б", 30.0), ("а", 15.0)]


def test_by_month():
    e = []
    tracker.add_expense(e, 10, "а", when=date(2026, 1, 5))
    tracker.add_expense(e, 20, "а", when=date(2026, 2, 5))
    assert len(tracker.by_month(e, 2026, 1)) == 1


def test_delete():
    e = []
    tracker.add_expense(e, 10, "а")
    tracker.delete_expense(e, 1)
    assert e == []
    with pytest.raises(IndexError):
        tracker.delete_expense(e, 1)


def test_save_load(tmp_path):
    p = tmp_path / "x.json"
    e = tracker.add_expense([], 12.34, "їжа", "обід")
    tracker.save(e, p)
    assert tracker.load(p) == e
