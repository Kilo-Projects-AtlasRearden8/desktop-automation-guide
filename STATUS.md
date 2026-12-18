# STATUS

## What was built

A beginner manual for automating repetitive desktop tasks, published by
Asdale Dynamics, LLC. The project is local-first: scripts run only on your own
computer, nothing is uploaded, and no subscriptions are required.

### Scripts (`scripts/`)
- `common.py` — shared safety helpers (dry-run, confirm, unique destinations)
- `rename_files.py` — batch-rename files with a `{n}` counter
- `organize_downloads.py` — move files into dated category folders
- `fill_form.py` — fill a local HTML form from a JSON data file
- `templates/practice_form.html` — practice HTML form
- `templates/practice_form.json` — example form data

### Tests (`tests/`)
- `test_automation.py` — 9 offline pytest tests covering all scripts

### Docs (`docs/`)
- `getting-started.md` (3432 words)
- `renaming-files.md` (3010 words)
- `organizing-downloads.md` (3009 words)
- `filling-forms.md` (3053 words)
- `checklist.md` — printable starter checklist

All guide docs link to each other with working relative links.

### Static HTML site (`static/`)
- `index.html`, `style.css`, plus one HTML page per guide and the checklist,
  all interlinked with local relative links.

### Project files
- `idea.md` — problem/who/today/alternatives/why/verdict (VERDICT: BUILD)
- `README.md` — Usage section with copy-paste commands
- `LICENSE` — MIT, Copyright (c) 2026 Asdale Dynamics, LLC

## How to run it

Prerequisite: Python 3.8 or newer (`python3 --version`).

Run the test suite (offline):

```bash
python3 -m pytest tests -q
```

Rename files (preview first):

```bash
python3 scripts/rename_files.py <folder> --pattern "*.jpg" \
    --replacement "photo_{n}.jpg" --dry-run
python3 scripts/rename_files.py <folder> --pattern "*.jpg" \
    --replacement "photo_{n}.jpg"
```

Organize Downloads:

```bash
python3 scripts/organize_downloads.py ~/Downloads --dry-run
python3 scripts/organize_downloads.py ~/Downloads
```

Fill a form:

```bash
python3 scripts/fill_form.py scripts/templates/practice_form.json \
    scripts/templates/practice_form.html output/filled_form.html
```

Open `output/filled_form.html` in a browser to review.

## Verification results

- `python3 -m pytest tests -q`: 9 passed.
- End-to-end run of `rename_files.py`, `organize_downloads.py`, and
  `fill_form.py` against temp files: all completed successfully; files were
  renamed, moved into dated category folders, and the form output contained
  the expected filled values.
- No `.github/workflows` files. No stubs, TODOs, or placeholder content.
- No secrets, API keys, or personal data in any file.
- Credit to Asdale Dynamics, LLC appears in README.md and LICENSE.
- All 4 guide docs exceed 3000 words (3009–3432 words each).
- Static HTML site renders correctly with working local links.
- LICENSE contains exact copyright line: `Copyright (c) 2026 Asdale Dynamics, LLC`.

## Known gaps

- `fill_form.py` handles inputs, text areas, and select drop-downs; checkboxes
  and radio buttons are not filled automatically (documented in the forms
  guide).
- Scripts process one folder at a time and do not descend into subfolders.
- Organize uses a fixed `YYYY-MM-DD` date format and fixed category list.