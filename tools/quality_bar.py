# Quality-bar runner for the three-problem pack.
from __future__ import annotations

import argparse
import importlib.util
import json
import sys
import traceback
from collections import defaultdict
from pathlib import Path
from types import ModuleType

ROOT = Path(__file__).resolve().parents[1]
TOOLS = Path(__file__).resolve().parent
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))

from compile import CompileError  # noqa: E402
from judge import run_source  # noqa: E402
from limits import PROBLEMS, problem_dir, timeout_for  # noqa: E402


def load_module(path: Path, name: str) -> ModuleType:
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise ImportError(f"cannot load {path}")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def classify_solution(path: Path) -> str:
    stem = path.stem
    if stem.startswith("ac"):
        return "AC"
    if stem.startswith("tle"):
        return "TLE"
    if stem.startswith("wa"):
        return "WA"
    return "OTHER"


def collect_tests(gen: ModuleType, fast: bool) -> dict[str, str]:
    tests = {}
    tests.update(gen.handmade_suite())
    tests.update(gen.generated_suite(fast=fast))
    return tests


def write_committed_samples(slug: str, tests: dict[str, str]) -> None:
    out_dir = problem_dir(slug) / "tests"
    out_dir.mkdir(parents=True, exist_ok=True)
    for name, body in tests.items():
        if name.startswith("rand_") or name.startswith("large") or name == "tle_bait":
            continue
        (out_dir / f"{name}.in").write_text(body, encoding="utf-8")


def evaluate_problem(slug: str, fast: bool, skip_tle: bool, build_dir: Path) -> dict:
    pdir = problem_dir(slug)
    checker = load_module(pdir / "checker.py", f"{slug}_checker")
    validator = load_module(pdir / "validator.py", f"{slug}_validator")
    gen = load_module(pdir / "generator.py", f"{slug}_gen")
    tests = collect_tests(gen, fast=fast)
    write_committed_samples(slug, tests)

    solutions = sorted((pdir / "solutions").glob("*.cpp")) + sorted(
        (pdir / "solutions").glob("*.py")
    )
    per_sol: dict[str, dict[str, int]] = {}
    failures: list[dict] = []
    hack_hits: dict[str, list[str]] = defaultdict(list)

    for sol in solutions:
        kind = classify_solution(sol)
        if skip_tle and kind == "TLE":
            continue
        stats = {"OK": 0, "WA": 0, "PE": 0, "RE": 0, "TLE": 0, "CE": 0, "FAIL": 0}
        tl = timeout_for(sol)
        if kind == "TLE":
            tl = min(tl, 0.8)
        for tname, inp in tests.items():
            if kind == "TLE" and tname != "tle_bait" and not tname.startswith("hack_"):
                # Keep TLE programs off the full random suite (they are intentionally slow).
                if tname not in {"sample", "sample_possible", "single", "direct", "two"}:
                    continue
            try:
                validator.validate(inp)
            except Exception as exc:  # noqa: BLE001
                failures.append(
                    {
                        "solution": sol.name,
                        "test": tname,
                        "verdict": "FAIL",
                        "detail": f"validator rejected generated test: {exc}",
                    }
                )
                stats["FAIL"] += 1
                continue
            run = run_source(sol, build_dir / slug, inp, tl)
            if run.verdict != "OK":
                stats[run.verdict] += 1
                if kind == "TLE" and run.verdict == "TLE":
                    hack_hits[sol.name].append(tname)
                if kind == "AC":
                    failures.append(
                        {
                            "solution": sol.name,
                            "test": tname,
                            "verdict": run.verdict,
                            "detail": (run.stderr or "")[:400],
                        }
                    )
                continue
            cverdict, detail = checker.check(inp, run.stdout)
            stats[cverdict] = stats.get(cverdict, 0) + 1
            if kind == "AC" and cverdict != "OK":
                failures.append(
                    {
                        "solution": sol.name,
                        "test": tname,
                        "verdict": cverdict,
                        "detail": detail,
                    }
                )
            if kind == "WA" and cverdict != "OK":
                hack_hits[sol.name].append(tname)
            if kind == "TLE" and run.verdict == "TLE":
                hack_hits[sol.name].append(tname)
        per_sol[sol.name] = stats

        if kind == "WA" and not hack_hits[sol.name]:
            failures.append(
                {
                    "solution": sol.name,
                    "test": "*",
                    "verdict": "LEAK",
                    "detail": "WA solution was not rejected by any test",
                }
            )
        if kind == "TLE" and stats["TLE"] == 0:
            failures.append(
                {
                    "solution": sol.name,
                    "test": "tle_bait",
                    "verdict": "LEAK",
                    "detail": "intended TLE solution finished within the time limit",
                }
            )

    ac_ok = True
    for name, stats in per_sol.items():
        if classify_solution(Path(name)) != "AC":
            continue
        bad = stats["WA"] + stats["PE"] + stats["RE"] + stats["TLE"] + stats["CE"] + stats["FAIL"]
        if bad:
            ac_ok = False

    return {
        "slug": slug,
        "n_tests": len(tests),
        "solutions": per_sol,
        "hack_hits": dict(hack_hits),
        "failures": failures,
        "ac_pass": ac_ok,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Confirm AC pass / WA fail / TLE trips.")
    parser.add_argument("--fast", action="store_true", help="fewer generated tests")
    parser.add_argument("--skip-tle", action="store_true", help="do not run tle_* solutions")
    parser.add_argument(
        "--json-out",
        type=Path,
        default=ROOT / "data" / "quality_report.json",
    )
    args = parser.parse_args()

    build_dir = ROOT / "build"
    build_dir.mkdir(exist_ok=True)
    args.json_out.parent.mkdir(parents=True, exist_ok=True)

    report = {"problems": [], "quality_bar": "PASS", "error": None}
    try:
        for spec in PROBLEMS:
            print(f"== {spec.letter}. {spec.title} ==")
            result = evaluate_problem(spec.slug, args.fast, args.skip_tle, build_dir)
            report["problems"].append(result)
            for name, stats in result["solutions"].items():
                print(f"  {name:32} {stats}")
            if result["failures"]:
                report["quality_bar"] = "FAIL"
                for item in result["failures"][:8]:
                    print(f"  ! {item}")
            elif not result["ac_pass"]:
                report["quality_bar"] = "FAIL"
            else:
                print("  quality bar: local PASS")
    except CompileError as exc:
        report["quality_bar"] = "FAIL"
        report["error"] = str(exc)
        print(exc, file=sys.stderr)
    except Exception as exc:  # noqa: BLE001
        report["quality_bar"] = "FAIL"
        report["error"] = traceback.format_exc()
        print(report["error"], file=sys.stderr)

    args.json_out.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(f"\nWrote {args.json_out}")
    print("QUALITY BAR:", report["quality_bar"])
    return 0 if report["quality_bar"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
