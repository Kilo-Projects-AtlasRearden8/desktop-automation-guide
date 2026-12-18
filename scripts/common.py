"""Shared safety helpers for the desktop automation scripts.

Every script in this folder is local-first: it only touches files on your own
computer, never sends data anywhere, and always supports a dry-run mode so you
can preview changes before they happen.
"""

from __future__ import annotations

import argparse
import datetime as _dt
import json
import logging
import shutil
import sys
from pathlib import Path
from typing import Iterable

LOG_FORMAT = "%(asctime)s %(levelname)s %(message)s"


def setup_logging(verbose: bool = False) -> None:
    logging.basicConfig(
        level=logging.DEBUG if verbose else logging.INFO,
        format=LOG_FORMAT,
    )


def confirm(prompt: str, yes: bool = False) -> bool:
    """Ask the user to confirm. Returns True when --yes is passed or the user
    answers y/yes. Safe for non-interactive use with --yes."""
    if yes:
        return True
    answer = input(f"{prompt} [y/N] ").strip().lower()
    return answer in ("y", "yes")


def timestamp() -> str:
    return _dt.datetime.now().strftime("%Y%m%d_%H%M%S")


def list_files(directory: Path, pattern: str = "*") -> list[Path]:
    """Return sorted files under *directory* matching *pattern* (not recursive)."""
    directory = directory.expanduser().resolve()
    if not directory.is_dir():
        raise NotADirectoryError(f"Not a directory: {directory}")
    return sorted(p for p in directory.glob(pattern) if p.is_file())


def unique_destination(dest: Path) -> Path:
    """If *dest* already exists, append _1, _2, ... before the suffix."""
    if not dest.exists():
        return dest
    stem = dest.stem
    suffix = dest.suffix
    parent = dest.parent
    counter = 1
    while True:
        candidate = parent / f"{stem}_{counter}{suffix}"
        if not candidate.exists():
            return candidate
        counter += 1


def load_json(path: Path) -> dict:
    path = Path(path).expanduser().resolve()
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def write_text(path: Path, text: str) -> None:
    path = Path(path).expanduser().resolve()
    path.write_text(text, encoding="utf-8")


def read_text(path: Path) -> str:
    path = Path(path).expanduser().resolve()
    return path.read_text(encoding="utf-8")


def copy_file(src: Path, dst: Path) -> None:
    shutil.copy2(src, dst)


def move_file(src: Path, dst: Path) -> None:
    shutil.move(str(src), str(dst))


def ensure_dir(path: Path) -> Path:
    path = Path(path).expanduser().resolve()
    path.mkdir(parents=True, exist_ok=True)
    return path


def build_parser(description: str) -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview changes without modifying any files.",
    )
    parser.add_argument(
        "--yes",
        action="store_true",
        help="Skip confirmation prompts (useful in scripts).",
    )
    parser.add_argument(
        "-v",
        "--verbose",
        action="store_true",
        help="Enable verbose logging.",
    )
    return parser
