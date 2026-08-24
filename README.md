# Original Algorithmic Problems for AI Code Training

A three-problem pack built the way a competitive-programming **problem author + test engineer** actually ships work: English statements, intended C++/Python solutions, realistic wrong solutions, named hacking tests, generators, independent checkers, and a quality bar that refuses to go green unless every AC passes and every WA is caught.

Mindrift’s coding projects train models on contest problems and automatic graders. A model that is “almost right” is worse than a model that is obviously wrong if the tests never punish it. This repo is that punishment, written down.

## Who it is for

Reviewers for **Competitive Programming Problem Author & Test Engineer** (Mindrift / similar LLM-code-eval work). Also useful as a portfolio of problem-setting, not of dashboard CRUD.

## Architecture

```mermaid
flowchart LR
  GEN[Generators + named hacks] --> VAL[Validators]
  VAL --> SOL[AC / WA / TLE programs]
  SOL --> CHK[Independent checkers]
  CHK --> BAR[quality_bar.py]
  BAR --> JSON[data/quality_report.json]
```

Each problem’s checker **recomputes** the verdict. Unique-answer problems are not graded by `diff` against a golden file. Problem C allows many arrays; the checker verifies the OR constraints.

## Tech stack

- C++17 (`g++`, `-O2`)
- Python 3
- pytest
- GitHub Actions

CI YAML lives in `ci/quality-bar.yml`. Copy it to `.github/workflows/` after `gh auth refresh -s workflow` if you want Actions on GitHub (the publish token here could not push workflow files).

## Problems

| | Title | Core idea | Checker |
| --- | --- | --- | --- |
| A | Contiguous Proctor Load | Binary search + greedy partition | Unique; independent search |
| B | One Free Toll | Dijkstra + one coupon edge | Unique; two Dijkstra scans |
| C | Restore From Adjacent OR | AND construction + verify | **Multi-answer** |

Every WA has a `hacks/*.md` file: the bug, the input that breaks it, and the expected verdict.

## How to run (Windows PowerShell)

```powershell
cd C:\Users\HP\Desktop\projects\mindrift\Original-Algorithmic-Problems-For-AI-Code-Training
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m pytest tests -q
python tools\quality_bar.py --fast
```

g++ must be on `PATH` (MSYS2 `ucrt64` is fine). Optional: `.\scripts\run.ps1 -Fast`

Full suite (more generated tests): `python tools\quality_bar.py`

## Sample data / seed

Handmade tests live under `problems/*/tests/` after the first quality-bar run, and are also constructed in `generator.py` (`handmade_suite`, seed `20260824` / `4242` / `99`). Example, problem A sample:

```
5 2
1 2 3 4 5
```

Official answer: `9`.

## What was hard

- Writing **WA that still look like contest code** (equal-length split, coupon-on-shortest-path, AND without verify) instead of `return 0`.
- Building one input per bug, then proving the AC still passes it.
- TLE programs that finish on hacks but trip the limit on `tle_bait` — `--fast` must still include that bait.
- 32-bit overflow WAs that only fail on `1e9` sums, not on the random suite.

## Results (measured on this machine, `--fast`)

Command: `python tools/quality_bar.py --fast` then `python -m pytest tests -q`.

| Problem | Tests | AC C++ | AC Python | WA files caught | TLE bait |
| --- | --- | --- | --- | --- | --- |
| A | 23 | 23/23 OK | 23/23 OK | 4/4 | 1 TLE |
| B | 13 | 13/13 OK | 13/13 OK | 4/4 | 1 TLE |
| C | 15 | 15/15 OK | 15/15 OK | 4/4 | 1 TLE |

pytest: **8 passed**. Quality bar: **PASS**.

These counts are from the local run that produced `data/quality_report.json` (that file is generated, not hand-edited). Re-run the command to reproduce.

## Interview talking points

1. Why zeroing the heaviest edge of the uncouponed shortest path is not a sound coupon strategy (problem B hack).
2. Why a checker, not `diff`, is required when several arrays satisfy the adjacent-OR constraints.
3. How you prove a WA is not a “maybe”: one committed input plus an independent checker.
4. Where 32-bit `int` dies on this pack (`3e9` and `2e9` paths).
5. What “quality bar” means in one sentence: AC pass, WA fail, TLE actually times out.

## License

MIT
