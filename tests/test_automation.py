"""Offline tests for the desktop automation scripts.

Run with:  python -m pytest tests -q
"""

import json
from pathlib import Path

import pytest

sys_path_inserted = False


def _import_scripts():
    import sys
    from pathlib import Path

    scripts_dir = Path(__file__).resolve().parent.parent / "scripts"
    if str(scripts_dir) not in sys.path:
        sys.path.insert(0, str(scripts_dir))


_import_scripts()

from common import unique_destination  # noqa: E402
from organize_downloads import category_for, plan_moves  # noqa: E402
from rename_files import build_rename_map  # noqa: E402
from fill_form import fill_html  # noqa: E402


def test_unique_destination_no_collision(tmp_path):
    dest = tmp_path / "report.pdf"
    assert unique_destination(dest) == dest


def test_unique_destination_with_collision(tmp_path):
    dest = tmp_path / "report.pdf"
    dest.write_text("x")
    assert unique_destination(dest) == tmp_path / "report_1.pdf"
    (tmp_path / "report_1.pdf").write_text("x")
    assert unique_destination(dest) == tmp_path / "report_2.pdf"


def test_category_for_known_extensions():
    assert category_for(".jpg") == "images"
    assert category_for(".PDF") == "documents"
    assert category_for(".MP3") == "audio"
    assert category_for(".XYZ") == "other"


def test_plan_moves_creates_dated_folders(tmp_path):
    (tmp_path / "a.jpg").write_text("a")
    (tmp_path / "b.pdf").write_text("b")
    pairs = plan_moves([tmp_path / "a.jpg", tmp_path / "b.pdf"], "2026-12-18")
    dests = {p[1] for p in pairs}
    assert tmp_path / "2026-12-18_images" / "a.jpg" in dests
    assert tmp_path / "2026-12-18_documents" / "b.pdf" in dests


def test_build_rename_map_counter(tmp_path):
    (tmp_path / "a.jpg").write_text("a")
    (tmp_path / "b.jpg").write_text("b")
    pairs = build_rename_map(
        [tmp_path / "a.jpg", tmp_path / "b.jpg"], "*.jpg", "photo_{n}.jpg"
    )
    assert pairs[0][1].name == "photo_001.jpg"
    assert pairs[1][1].name == "photo_002.jpg"


def test_build_rename_map_avoids_collisions(tmp_path):
    (tmp_path / "a.jpg").write_text("a")
    (tmp_path / "photo_001.jpg").write_text("existing")
    pairs = build_rename_map(
        [tmp_path / "a.jpg"], "*.jpg", "photo_{n}.jpg"
    )
    assert pairs[0][1].name == "photo_001_1.jpg"


def test_fill_form_inputs_and_select():
    form = (
        '<form>'
        '<input name="first_name" value="">'
        '<textarea name="address"></textarea>'
        '<select name="newsletter">'
        '<option value="no">No</option>'
        '<option value="yes">Yes</option>'
        '</select>'
        '</form>'
    )
    data = {"first_name": "Dylan", "address": "123 Main St", "newsletter": "yes"}
    filled = fill_html(form, data)
    assert 'name="first_name" value="Dylan"' in filled
    assert "<textarea name=\"address\">123 Main St</textarea>" in filled
    assert 'option value="yes" selected' in filled
    no_option = filled[filled.index('value="no"'): filled.index('</option>', filled.index('value="no"'))]
    assert "selected" not in no_option


def test_fill_form_escapes_html():
    form = '<input name="comment" value="">'
    filled = fill_html(form, {"comment": '<script>alert("x")</script>'})
    assert '&lt;script&gt;' in filled


def test_load_json_and_write_roundtrip(tmp_path):
    from common import load_json, write_text

    p = tmp_path / "data.json"
    write_text(p, json.dumps({"a": 1}))
    assert load_json(p) == {"a": 1}
