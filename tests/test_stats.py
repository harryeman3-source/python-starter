import pytest

from starter.stats import mean, roll_dice


def test_mean():
    assert mean([1, 2, 3, 4]) == 2.5


def test_mean_empty_raises():
    with pytest.raises(ValueError):
        mean([])


def test_roll_dice_in_range():
    rolls = roll_dice(1000, seed=42)
    assert len(rolls) == 1000
    assert all(1 <= r <= 6 for r in rolls)
