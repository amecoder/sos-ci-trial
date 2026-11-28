"""CLI adapter."""

from __future__ import annotations

from calc.application.service import mean


def run(args: list[str]) -> str:
    """Return the mean of integer args as text."""
    return f"{mean([int(a) for a in args]):.2f}"
