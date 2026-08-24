"""Run a compiled/interpreted solution against stdin with a wall-clock limit."""

from __future__ import annotations

import subprocess
from dataclasses import dataclass
from pathlib import Path

from compile import CompileError, program_cmd


@dataclass
class RunResult:
    verdict: str
    stdout: str
    stderr: str
    elapsed_ms: float
    returncode: int | None


def run_cmd(cmd: list[str], stdin: str, timeout_s: float) -> RunResult:
    import time

    start = time.perf_counter()
    try:
        proc = subprocess.run(
            cmd,
            input=stdin,
            capture_output=True,
            text=True,
            timeout=timeout_s,
        )
        elapsed = (time.perf_counter() - start) * 1000.0
        if proc.returncode != 0:
            return RunResult("RE", proc.stdout, proc.stderr, elapsed, proc.returncode)
        return RunResult("OK", proc.stdout, proc.stderr, elapsed, proc.returncode)
    except subprocess.TimeoutExpired as exc:
        elapsed = (time.perf_counter() - start) * 1000.0
        out = exc.stdout.decode() if isinstance(exc.stdout, bytes) else (exc.stdout or "")
        err = exc.stderr.decode() if isinstance(exc.stderr, bytes) else (exc.stderr or "")
        return RunResult("TLE", out, err, elapsed, None)


def run_source(source: Path, build_dir: Path, stdin: str, timeout_s: float) -> RunResult:
    try:
        cmd = program_cmd(source, build_dir)
    except CompileError as exc:
        return RunResult("CE", "", str(exc), 0.0, None)
    return run_cmd(cmd, stdin, timeout_s)
