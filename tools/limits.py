"""Shared limits and problem registry for the quality bar."""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _env_float(name: str, default: float) -> float:
    raw = os.environ.get(name)
    if raw is None or raw.strip() == "":
        return default
    return float(raw)


TL_CPP = _env_float("TIME_LIMIT_CPP", 2.0)
TL_PY = _env_float("TIME_LIMIT_PY", 4.0)


@dataclass(frozen=True)
class Problem:
    slug: str
    letter: str
    title: str
    unique_answer: bool
    tle_n_hint: int


PROBLEMS = [
    Problem("A-contiguous-proctor-load", "A", "Contiguous Proctor Load", True, 2000),
    Problem("B-one-free-toll", "B", "One Free Toll", True, 4000),
    Problem("C-restore-from-adjacent-or", "C", "Restore From Adjacent OR", False, 2000),
]


def problem_dir(slug: str) -> Path:
    return ROOT / "problems" / slug


def timeout_for(source: Path) -> float:
    return TL_PY if source.suffix == ".py" else TL_CPP
