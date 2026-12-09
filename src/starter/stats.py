"""Small example module. Replace with your own code."""

import random


def mean(values: list[float]) -> float:
    """Return the average of a non-empty list of numbers."""
    if not values:
        raise ValueError("mean() needs at least one value")
    return sum(values) / len(values)


def roll_dice(n: int, sides: int = 6, seed: int | None = None) -> list[int]:
    """Roll a die with the given number of sides n times."""
    rng = random.Random(seed)
    return [rng.randint(1, sides) for _ in range(n)]
