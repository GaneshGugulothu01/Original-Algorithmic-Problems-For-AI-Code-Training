"""Unit tests that do not require compiling every WA on the full suite."""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
TOOLS = ROOT / "tools"
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))


def load(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


A = ROOT / "problems" / "A-contiguous-proctor-load"
B = ROOT / "problems" / "B-one-free-toll"
C = ROOT / "problems" / "C-restore-from-adjacent-or"


def test_a_sample_answer() -> None:
    checker = load(A / "checker.py", "A_checker")
    gen = load(A / "generator.py", "A_gen")
    inp = gen.handmade_suite()["sample"]
    assert checker.official_answer([1, 2, 3, 4, 5], 2) == 9
    assert checker.check(inp, "9\n")[0] == "OK"
    assert checker.check(inp, "8\n")[0] == "WA"


def test_a_hacks_break_intended_bugs() -> None:
    checker = load(A / "checker.py", "A_checker")
    gen = load(A / "generator.py", "A_gen")
    assert checker.check(gen.hack_equal_length(), "9\n")[0] == "OK"
    assert checker.check(gen.hack_equal_length(), "10\n")[0] == "WA"
    assert checker.check(gen.hack_greedy_average(), "12\n")[0] == "OK"
    assert checker.check(gen.hack_greedy_average(), "13\n")[0] == "WA"
    assert checker.check(gen.hack_binary_search_off_by_one(), "5\n")[0] == "OK"
    assert checker.check(gen.hack_binary_search_off_by_one(), "4\n")[0] == "WA"
    assert checker.check(gen.hack_int_overflow(), "3000000000\n")[0] == "OK"


def test_a_validator_rejects_bad_input() -> None:
    val = load(A / "validator.py", "A_val")
    with pytest.raises(ValueError):
        val.validate("2 3\n1 1\n")  # k > n
    with pytest.raises(ValueError):
        val.validate("2 1\n1 1")  # missing newline


def test_b_coupon_hack() -> None:
    checker = load(B / "checker.py", "B_checker")
    gen = load(B / "generator.py", "B_gen")
    inp = gen.hack_coupon_on_shortest_path()
    assert checker.check(inp, "1\n")[0] == "OK"
    assert checker.check(inp, "10\n")[0] == "WA"
    disc = gen.hack_disconnected()
    assert checker.check(disc, "-1\n")[0] == "OK"


def test_b_undirected_and_bfs_hacks() -> None:
    checker = load(B / "checker.py", "B_checker")
    gen = load(B / "generator.py", "B_gen")
    assert checker.check(gen.hack_undirected(), "100\n")[0] == "OK"
    assert checker.check(gen.hack_undirected(), "0\n")[0] == "WA"
    assert checker.check(gen.hack_weighted_as_bfs(), "10\n")[0] == "OK"
    assert checker.check(gen.hack_weighted_as_bfs(), "2\n")[0] == "WA"


def test_c_multiple_valid_outputs() -> None:
    checker = load(C / "checker.py", "C_checker")
    gen = load(C / "generator.py", "C_gen")
    possible = gen.handmade_suite()["sample_possible"]
    assert checker.check(possible, "1 0 2\n")[0] == "OK"
    # another valid array: 1 0 2 is the greedy one; 1 0 2 uniquely? 1|0=1, 0|2=2.
    # 1 1 2: 1|1=1, 1|2=3 != 2, invalid.
    impossible = gen.hack_no_verify()
    assert checker.check(impossible, "-1\n")[0] == "OK"
    assert checker.check(impossible, "1 0 0 1\n")[0] == "WA"


def test_c_or_construction_is_wrong() -> None:
    checker = load(C / "checker.py", "C_checker")
    gen = load(C / "generator.py", "C_gen")
    inp = gen.hack_or_construction()
    assert checker.check(inp, "-1\n")[0] == "WA"
    assert checker.check(inp, "1 3 2\n")[0] == "WA"
    assert checker.check(inp, "1 0 2\n")[0] == "OK"


def test_quality_bar_fast(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(ROOT)
    from quality_bar import evaluate_problem  # type: ignore

    build = ROOT / "build"
    result = evaluate_problem("A-contiguous-proctor-load", fast=True, skip_tle=True, build_dir=build)
    assert result["ac_pass"]
    assert not result["failures"]
    assert "wa_equal_length.cpp" in result["hack_hits"]
