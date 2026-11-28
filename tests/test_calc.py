"""Tests for calc."""

from __future__ import annotations

import pytest

from calc.adapter.cli.main import run
from calc.application.service import mean, total
from calc.domain.ops import divide


def test_total() -> None:
    assert total([1, 2, 3]) == 6


def test_mean() -> None:
    assert mean([2, 4]) == 3.0


def test_divide_by_zero() -> None:
    with pytest.raises(ValueError, match="division by zero"):
        divide(1, 0)


def test_run() -> None:
    assert run(["1", "2"]) == "1.50"
