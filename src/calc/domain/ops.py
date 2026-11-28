"""Domain operations."""

from __future__ import annotations


def add(a: int, b: int) -> int:
    """Return the sum of a and b."""
    return a + b


def divide(a: int, b: int) -> float:
    """Return a divided by b."""
    if b == 0:
        msg = "division by zero"
        raise ValueError(msg)
    return a / b
