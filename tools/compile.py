"""Compile C++ contest solutions for the local judge."""

from __future__ import annotations

import os
import shutil
import subprocess
import sys
from pathlib import Path

GXX = os.environ.get("GXX", "g++")
CXX_FLAGS = ["-std=c++17", "-O2", "-pipe", "-s"]


class CompileError(RuntimeError):
    pass


def need_gxx() -> str:
    path = shutil.which(GXX)
    if path is None:
        raise CompileError(
            f"C++ compiler {GXX!r} not found on PATH. Install MSYS2 g++ or set GXX."
        )
    return path


def exe_path(source: Path, build_dir: Path) -> Path:
    build_dir.mkdir(parents=True, exist_ok=True)
    name = source.stem + (".exe" if sys.platform == "win32" else "")
    return build_dir / name


def compile_cpp(source: Path, build_dir: Path) -> Path:
    gxx = need_gxx()
    out = exe_path(source, build_dir)
    stamp = build_dir / (source.stem + ".stamp")
    src_mtime = source.stat().st_mtime
    if out.exists() and stamp.exists() and float(stamp.read_text() or "0") >= src_mtime:
        return out
    cmd = [gxx, *CXX_FLAGS, "-o", str(out), str(source)]
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        raise CompileError(f"g++ failed for {source.name}:\n{proc.stderr}")
    stamp.write_text(str(src_mtime))
    return out


def program_cmd(source: Path, build_dir: Path) -> list[str]:
    if source.suffix == ".py":
        return [sys.executable, str(source)]
    if source.suffix in {".cpp", ".cc", ".cxx"}:
        return [str(compile_cpp(source, build_dir))]
    raise CompileError(f"Unsupported source: {source}")
