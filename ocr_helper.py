# -*- coding: utf-8 -*-
"""Offline screenshot OCR using Windows built-in Windows.Media.Ocr."""

from __future__ import annotations

import subprocess
from pathlib import Path

OCR_SCRIPT = Path(__file__).parent / "ocr.ps1"


def extract_text_from_image(image_path: str | Path) -> str:
    """Extract text from a screenshot image via Windows built-in OCR."""
    path = Path(image_path).resolve()
    if not path.exists():
        raise FileNotFoundError(f"Image not found: {path}")

    cmd = [
        "powershell",
        "-NoProfile",
        "-NonInteractive",
        "-ExecutionPolicy",
        "Bypass",
        "-File",
        str(OCR_SCRIPT),
        "-ImagePath",
        str(path),
    ]
    proc = subprocess.run(
        cmd,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=30,
    )
    if proc.returncode != 0:
        err = (proc.stderr or proc.stdout or "OCR failed").strip()
        raise RuntimeError(f"OCR failed: {err}")

    return proc.stdout.strip()
