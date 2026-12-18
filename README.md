# Desktop Automation Guide

A beginner-friendly manual for automating repetitive desktop tasks — renaming
files, organizing downloads, and filling forms — using free, local-first Python
scripts. No subscriptions, no cloud, nothing uploaded. Everything runs on your
computer.

Published by **Asdale Dynamics, LLC** (Indiana, formed October 2026), a company
focused on beginner-friendly AI education, books, and practical tools.

---

## Quick Start

### Prerequisites

- Python 3.8 or newer
- A terminal (Terminal.app on macOS, Command Prompt or PowerShell on Windows)

```bash
python3 --version
# Should show Python 3.8+
```

### Run Tests (Offline)

```bash
python3 -m pytest tests -q
```

All 9 tests pass without internet access and without touching your real files.

---

## Usage

### 1. Rename Files in Bulk

Preview first (no files are changed):

```bash
python3 scripts/rename_files.py ~/Pictures/vacation --pattern "*.jpg" \
    --replacement "trip_{n}.jpg" --dry-run
```

When the preview looks correct, run for real:

```bash
python3 scripts/rename_files.py ~/Pictures/vacation --pattern "*.jpg" \
    --replacement "trip_{n}.jpg"
```

Confirm with `y`. Add `--yes` to skip the confirmation prompt once you trust the
script.

The `{n}` placeholder becomes a zero-padded counter: `trip_001.jpg`,
`trip_002.jpg`, etc. Existing files are never overwritten — collisions get
`_1`, `_2` suffixes automatically.

### 2. Organize Your Downloads Folder

Preview what would be moved:

```bash
python3 scripts/organize_downloads.py ~/Downloads --dry-run
```

Run for real:

```bash
python3 scripts/organize_downloads.py ~/Downloads
```

Files are moved into dated category folders like:

```
~/Downloads/
  2026-12-18_images/
  2026-12-18_documents/
  2026-12-18_archives/
  ...
```

Categories: images, documents, archives, audio, video, scripts, installers,
other. Existing files are never overwritten.

### 3. Fill a Local Form

```bash
python3 scripts/fill_form.py scripts/templates/practice_form.json \
    scripts/templates/practice_form.html output/filled_form.html
```

Open `output/filled_form.html` in your browser to review. Nothing is submitted
to the internet — the script only fills a local HTML file.

---

## Safety First

- **Always preview first** — every script supports `--dry-run`
- **Never overwrites** — existing files get `_1`, `_2` suffixes instead
- **Local only** — scripts never upload data or require internet
- **Back up first** — copy important folders before running on them
- **No secrets** — never put passwords or API keys in data files

Read the full safety guide in `docs/getting-started.md`.

---

## Documentation

| Guide | Markdown | HTML |
|-------|----------|------|
| Getting Started | `docs/getting-started.md` | `static/getting-started.html` |
| Renaming Files | `docs/renaming-files.md` | `static/renaming-files.html` |
| Organizing Downloads | `docs/organizing-downloads.md` | `static/organizing-downloads.html` |
| Filling Forms | `docs/filling-forms.md` | `static/filling-forms.html` |
| Starter Checklist | `docs/checklist.md` | `static/checklist.html` |

Each guide is 3,000+ words with step-by-step instructions, real examples, and
troubleshooting. All docs link to each other with working relative links.

**Static HTML site:** Open `static/index.html` in a browser for a polished
reading experience with navigation.

---

## Project Structure

```
desktop-automation-guide/
├── idea.md                 # Problem/verdict analysis
├── README.md               # This file
├── LICENSE                 # MIT License
├── STATUS.md               # Build verification
├── scripts/
│   ├── common.py           # Shared safety helpers
│   ├── rename_files.py     # Batch rename files
│   ├── organize_downloads.py  # Organize downloads by category/date
│   ├── fill_form.py        # Fill local HTML forms
│   └── templates/
│       ├── practice_form.html
│       └── practice_form.json
├── tests/
│   └── test_automation.py  # 9 offline pytest tests
├── docs/
│   ├── getting-started.md  (3432 words)
│   ├── renaming-files.md   (3010 words)
│   ├── organizing-downloads.md (3009 words)
│   ├── filling-forms.md    (3053 words)
│   └── checklist.md        (printable)
└── static/
    ├── index.html
    ├── style.css
    ├── getting-started.html
    ├── renaming-files.html
    ├── organizing-downloads.html
    ├── filling-forms.html
    └── checklist.html
```

---

## License

MIT License — see `LICENSE` file.

Copyright (c) 2026 Asdale Dynamics, LLC