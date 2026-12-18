"""Fill a local HTML form with values from a JSON data file.

This is a safe, local-first way to practice form filling: nothing is submitted
to the internet, no browser automation is required, and the result is a new
HTML file you can open in your browser to review.

Usage:
    python scripts/fill_form.py templates/practice_form.json \
        templates/practice_form.html output/filled_form.html

The JSON maps form field names to values:

    {
      "first_name": "Dylan",
      "last_name": "Asdale",
      "email": "dylan@example.com",
      "newsletter": "yes"
    }

Inputs, textareas, and select options matching a field name are filled.
Existing destination files are never overwritten.
"""

from __future__ import annotations

import argparse
import html
import json
import logging
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import (  # noqa: E402
    build_parser,
    ensure_dir,
    load_json,
    read_text,
    setup_logging,
    unique_destination,
    write_text,
)

LOG = logging.getLogger(__name__)

INPUT_RE = re.compile(
    r'<input\b([^>]*?name=["\'](?P<name>[^"\']+)["\'][^>]*)>', re.IGNORECASE
)
TEXTAREA_RE = re.compile(
    r'<textarea\b([^>]*?name=["\'](?P<name>[^"\']+)["\'][^>]*?)>(?P<content>.*?)</textarea>',
    re.IGNORECASE | re.DOTALL,
)
SELECT_OPTION_RE = re.compile(
    r'<option\b([^>]*?value=["\'](?P<value>[^"\']+)["\'][^>]*?)>(?P<label>.*?)</option>',
    re.IGNORECASE | re.DOTALL,
)
SELECT_RE = re.compile(
    r'<select\b(?P<attrs>[^>]*?name=["\'](?P<name>[^"\']+)["\'][^>]*?)>(?P<content>.*?)</select>',
    re.IGNORECASE | re.DOTALL,
)


def fill_input(tag_attrs: str, value: str) -> str:
    """Return an input tag with value= set, preserving the rest of the tag."""
    if re.search(r'\bvalue\s*=', tag_attrs, re.IGNORECASE):
        tag_attrs = re.sub(
            r'\bvalue\s*=\s*["\'][^"\']*["\']',
            f'value="{html.escape(value, quote=True)}"',
            tag_attrs,
            count=1,
        )
    else:
        separator = " " if tag_attrs.strip() else ""
        tag_attrs = f"{tag_attrs}{separator}value=\"{html.escape(value, quote=True)}\""
    return f"<input{tag_attrs}>"


def fill_textarea(match: re.Match, value: str) -> str:
    return f"<textarea{match.group(1)}>{html.escape(value)}</textarea>"


def fill_select(match: re.Match, value: str) -> str:
    attrs = match.group("attrs")
    content = match.group("content")

    def mark_selected(option_match: re.Match) -> str:
        option_attrs = option_match.group(1)
        label = option_match.group(3)
        if option_match.group(2) == value:
            if "selected" not in option_attrs:
                separator = " " if option_attrs.strip() else ""
                option_attrs = f"{option_attrs}{separator}selected"
        return f"<option{option_attrs}>{label}</option>"

    content = SELECT_OPTION_RE.sub(mark_selected, content)
    return f"<select{attrs}>{content}</select>"


def fill_html(html_text: str, data: dict) -> str:
    for name, value in data.items():
        value = str(value)

        def repl_input(match: re.Match) -> str:
            if match.group("name") == name:
                return fill_input(match.group(1), value)
            return match.group(0)

        html_text = INPUT_RE.sub(repl_input, html_text)
        html_text = TEXTAREA_RE.sub(
            lambda m: fill_textarea(m, value) if m.group("name") == name else m.group(0),
            html_text,
        )
        html_text = SELECT_RE.sub(
            lambda m: fill_select(m, value) if m.group("name") == name else m.group(0),
            html_text,
        )
    return html_text


def main(argv: list[str] | None = None) -> int:
    parser = build_parser(
        "Fill a local HTML form with values from a JSON data file (no browser needed)."
    )
    parser.add_argument("data", help="JSON file mapping form field names to values.")
    parser.add_argument("form", help="HTML file containing the form to fill.")
    parser.add_argument("output", help="Path for the filled HTML output file.")
    args = parser.parse_args(argv)
    setup_logging(args.verbose)

    try:
        data = load_json(Path(args.data))
    except (FileNotFoundError, json.JSONDecodeError) as exc:
        logging.error("Could not read data file %s: %s", args.data, exc)
        return 2

    try:
        form_text = read_text(Path(args.form))
    except FileNotFoundError as exc:
        logging.error("Could not read form file %s: %s", args.form, exc)
        return 2

    filled = fill_html(form_text, data)
    output = Path(args.output)
    if output.exists() and not args.dry_run:
        output = unique_destination(output)
        logging.warning("Output exists; writing to %s instead", output)

    if args.dry_run:
        logging.info("[dry-run] would write %d byte(s) to %s", len(filled), output)
        return 0

    ensure_dir(output.parent)
    write_text(output, filled)
    logging.info("Wrote filled form to %s (%d bytes)", output, len(filled))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
