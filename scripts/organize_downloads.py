"""Organize a downloads folder into dated subfolders.

Usage (dry run first!):
    python scripts/organize_downloads.py ~/Downloads --dry-run

Then run for real:

    python scripts/organize_downloads.py ~/Downloads --yes

Files are grouped by category (images, documents, archives, audio, video,
scripts, other) into folders named like 2026-12-18_images inside the target
folder. Existing files are never overwritten.
"""

from __future__ import annotations

import argparse
import logging
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import (  # noqa: E402
    build_parser,
    confirm,
    ensure_dir,
    list_files,
    move_file,
    setup_logging,
    unique_destination,
)

LOG = logging.getLogger(__name__)

CATEGORIES = {
    "images": {".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp", ".svg", ".ico", ".tiff"},
    "documents": {".pdf", ".doc", ".docx", ".xls", ".xlsx", ".ppt", ".pptx", ".txt", ".rtf", ".odt", ".csv"},
    "archives": {".zip", ".rar", ".7z", ".tar", ".gz", ".bz2", ".iso", ".dmg"},
    "audio": {".mp3", ".wav", ".flac", ".aac", ".ogg", ".m4a"},
    "video": {".mp4", ".mov", ".avi", ".mkv", ".wmv", ".flv", ".webm"},
    "scripts": {".py", ".js", ".ts", ".sh", ".bat", ".ps1", ".rb", ".pl"},
    "installers": {".exe", ".msi", ".pkg", ".deb", ".rpm", ".appimage"},
}


def category_for(suffix: str) -> str:
    suffix = suffix.lower()
    for category, extensions in CATEGORIES.items():
        if suffix in extensions:
            return category
    return "other"


def plan_moves(files: list[Path], stamp: str) -> list[tuple[Path, Path]]:
    """Compute (source, destination) pairs without touching the filesystem."""
    pairs: list[tuple[Path, Path]] = []
    for src in files:
        cat = category_for(src.suffix)
        folder = src.parent / f"{stamp}_{cat}"
        dest = folder / src.name
        dest = unique_destination(dest)
        pairs.append((src, dest))
        LOG.debug("planned: %s -> %s", src, dest)
    return pairs


def apply_moves(pairs: list[tuple[Path, Path]]) -> int:
    moved = 0
    for src, dest in pairs:
        if src == dest:
            continue
        ensure_dir(dest.parent)
        logging.info("moving %s -> %s", src, dest)
        move_file(src, dest)
        moved += 1
    return moved


def main(argv: list[str] | None = None) -> int:
    parser = build_parser(
        "Organize a downloads folder into dated category subfolders (dry-run by default)."
    )
    parser.add_argument("directory", help="Folder to organize (e.g. ~/Downloads).")
    args = parser.parse_args(argv)
    setup_logging(args.verbose)

    try:
        files = list_files(Path(args.directory), "*")
    except NotADirectoryError as exc:
        logging.error("%s", exc)
        return 2

    if not files:
        logging.warning("No files found in %s", args.directory)
        return 0

    stamp = __import__("datetime").datetime.now().strftime("%Y-%m-%d")
    pairs = plan_moves(files, stamp)
    changes = [p for p in pairs if p[0] != p[1]]
    logging.info(
        "Found %d file(s); %d would be moved into dated folders.", len(files), len(changes)
    )
    for src, dest in changes:
        logging.info("  %s -> %s", src, dest)

    if not changes:
        logging.info("Nothing to move.")
        return 0

    if args.dry_run:
        logging.info("Dry run complete. No files were changed.")
        return 0

    if not confirm(f"Move {len(changes)} file(s)?", yes=args.yes):
        logging.info("Cancelled by user.")
        return 1

    applied = apply_moves(changes)
    logging.info("Done. Moved %d file(s).", applied)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
