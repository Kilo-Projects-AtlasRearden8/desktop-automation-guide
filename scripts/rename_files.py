"""Batch rename files in a folder.

Usage (dry run first!):
    python scripts/rename_files.py ~/Downloads --pattern "*.jpg" \
        --replacement "photo_{n}.jpg" --dry-run

Once you are happy with the preview, run without --dry-run (and add --yes to skip
the confirmation prompt):

    python scripts/rename_files.py ~/Downloads --pattern "*.jpg" \
        --replacement "photo_{n}.jpg" --yes

The {n} placeholder is replaced with a zero-padded counter starting at 1.
Existing destination names are never overwritten: a _1, _2, ... suffix is added
when a collision would occur.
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
    list_files,
    setup_logging,
    unique_destination,
)

LOG = logging.getLogger(__name__)


def build_rename_map(
    files: list[Path],
    pattern: str,
    replacement: str,
) -> list[tuple[Path, Path]]:
    """Compute (source, destination) pairs without touching the filesystem."""
    counter = 0
    pairs: list[tuple[Path, Path]] = []
    for src in files:
        counter += 1
        if "{n}" in replacement:
            name = replacement.replace("{n}", f"{counter:03d}")
        else:
            name = replacement
        dest = src.with_name(name)
        dest = unique_destination(dest)
        pairs.append((src, dest))
        LOG.debug("planned: %s -> %s", src, dest)
    return pairs


def apply_renames(pairs: list[tuple[Path, Path]]) -> int:
    renamed = 0
    for src, dest in pairs:
        if src == dest:
            continue
        logging.info("renaming %s -> %s", src, dest)
        src.rename(dest)
        renamed += 1
    return renamed


def main(argv: list[str] | None = None) -> int:
    parser = build_parser("Batch rename files in a folder (dry-run by default).")
    parser.add_argument("directory", help="Folder containing the files to rename.")
    parser.add_argument(
        "--pattern",
        default="*",
        help="Glob pattern for files to rename (default: *).",
    )
    parser.add_argument(
        "--replacement",
        required=True,
        help="New name pattern. Use {n} for a counter.",
    )
    args = parser.parse_args(argv)
    setup_logging(args.verbose)

    try:
        files = list_files(Path(args.directory), args.pattern)
    except NotADirectoryError as exc:
        logging.error("%s", exc)
        return 2

    if not files:
        logging.warning("No files matched pattern %r in %s", args.pattern, args.directory)
        return 0

    pairs = build_rename_map(files, args.pattern, args.replacement)
    changes = [p for p in pairs if p[0] != p[1]]
    logging.info(
        "Found %d matching file(s); %d would be renamed.", len(files), len(changes)
    )
    for src, dest in changes:
        logging.info("  %s -> %s", src, dest)

    if not changes:
        logging.info("Nothing to rename.")
        return 0

    if args.dry_run:
        logging.info("Dry run complete. No files were changed.")
        return 0

    if not confirm(f"Rename {len(changes)} file(s)?", yes=args.yes):
        logging.info("Cancelled by user.")
        return 1

    applied = apply_renames(changes)
    logging.info("Done. Renamed %d file(s).", applied)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
