param(
    [switch]$Fast,
    [switch]$SkipTle
)

$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot\..

if (-not (Test-Path .venv)) {
    python -m venv .venv
}
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
$flags = @()
if ($Fast) { $flags += "--fast" }
if ($SkipTle) { $flags += "--skip-tle" }
.\.venv\Scripts\python.exe -m pytest tests -q
.\.venv\Scripts\python.exe tools\quality_bar.py @flags
