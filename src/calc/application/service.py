"""Use cases."""

from __future__ import annotations

from calc.domain.ops import add, divide


def total(values: list[int]) -> int:
    """Sum all values."""
    result = 0
    for v in values:
        result = add(result, v)
    return result


def mean(values: list[int]) -> float:
    """Average of values."""
    return divide(total(values), len(values))
