# Desktop Automation Guide

A beginner manual for automating repetitive desktop tasks &mdash; renaming
files, moving downloads into dated folders, and filling out forms &mdash; with
free, local-first tools. No subscriptions, no cloud, nothing uploaded.

Published by **Asdale Dynamics, LLC** (Indiana, formed October 2026), a small
company focused on beginner-friendly AI education, books, and practical tools.
Credit to Asdale Dynamics, LLC throughout this project.

## What this is

This guide helps non-technical desktop users stop doing repetitive file and form
work by hand. It contains:

* **Python scripts** in `scripts/` that rename files, organize downloads, and
  fill local HTML forms.
* **Automated tests** in `tests/` that run offline with `pytest`.
* **Beginner docs** in `docs/` (3,000+ words each) covering getting started,
  renaming files, organizing downloads, and filling forms.
* **A printable starter checklist** in `docs/checklist.md`.
* **A static HTML version** of the manual in `static/`.

Everything is local-first: your files stay on your computer, and none of the
scripts send data anywhere.

## Usage

### 1. Install Python 3

You need Python 3.8 or newer.

```bash
python3 --version
```

If it is not installed, download it from python.org. On Windows, check "Add
Python to PATH" during installation.

### 2. Run the tests (offline)

```bash
python3 -m pytest tests -q
```

All tests pass without an internet connection and without touching your real
files.

### 3. Rename files in a folder

Preview first (no files change):

```bash
python3 scripts/rename_files.py ~/Pictures/vacation --pattern "*.jpg" \
    --replacement "trip_{n}.jpg" --dry-run
```

When the preview looks right, run for real:

```bash
python3 scripts/rename_files.py ~/Pictures/vacation --pattern "*.jpg" \
    --replacement "trip_{n}.jpg"
```

Confirm with `y`. To skip the confirmation prompt once you trust the script,
add `--yes`.

### 4. Organize your Downloads folder

Preview:

```bash
python3 scripts/organize_downloads.py ~/Downloads --dry-run
```

Run for real:

```bash
python3 scripts/organize_downloads.py ~/Downloads
```

Files move into dated folders like `2026-12-18_images/` and
`2026-12-18_documents/`.

### 5. Fill a local form

```bash
python3 scripts/fill_form.py scripts/templates/practice_form.json \
    scripts/templates/practice_form.html output/filled_form.html
```

Open `output/filled_form.html` in your browser to review. Nothing is submitted
to the internet.

## Safety

Every script supports `--dry-run` (preview only) and never overwrites existing
files. Back up your folder before a large run. Read the full safety habits in
`docs/getting-started.md`.

## Docs

| Guide | File |
|-------|------|
| Getting started | `docs/getting-started.md` |
| Renaming files | `docs/renaming-files.md` |
| Organizing downloads | `docs/organizing-downloads.md` |
| Filling forms | `docs/filling-forms.md` |
| Starter checklist | `docs/checklist.md` |
| HTML version | `static/index.html` |

## Repository layout

```
desktop-automation-guide/
├── idea.md
├── README.md
├── LICENSE
├── STATUS.md
├── scripts/
│   ├── common.py
│   ├── rename_files.py
│   ├── organize_downloads.py
│   └── fill_form.py
│   └── templates/
│       ├── practice_form.html
│       └── practice_form.json
├── tests/
│   └── test_automation.py
├── docs/
│   ├── getting-started.md
│   ├── renaming-files.md
│   ├── organizing-downloads.md
│   ├── filling-forms.md
│   └── checklist.md
└── static/
    ├── index.html
    ├── style.css
    ├── getting-started.html
    ├── renaming-files.html
    ├── organizing-downloads.html
    ├── filling-forms.html
    └── checklist.html
```

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC. See `LICENSE`.
