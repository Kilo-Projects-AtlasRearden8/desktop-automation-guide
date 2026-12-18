# Desktop Automation Starter Checklist

Print this checklist and keep it by your computer. It covers the safety habits
and commands from the Asdale Dynamics desktop automation guide.

Published by Asdale Dynamics, LLC.

## Before you start

- [ ] I have Python 3 installed (`python3 --version` shows 3.8 or newer).
- [ ] I know where my terminal/command prompt is.
- [ ] I have a text editor available (Notepad, TextEdit, VS Code, etc.).
- [ ] I have copied this guide's `scripts/` folder to my computer.
- [ ] I know the path to the folder I want to work on (for example, `~/Downloads`).

## Before every automation run

- [ ] I backed up the folder I am about to change (copy it to another location).
- [ ] I ran the script with `--dry-run` first and read the preview.
- [ ] The preview shows the exact changes I expect.
- [ ] I am not putting passwords, secrets, or personal identification numbers into any data file.

## Renaming files (`scripts/rename_files.py`)

- [ ] I chose a folder and a pattern (for example, `--pattern "*.jpg"`).
- [ ] I chose a replacement using `{n}` for the counter (for example, `--replacement "photo_{n}.jpg"`).
- [ ] I ran with `--dry-run` and checked each `old -> new` line.
- [ ] I ran without `--dry-run` and confirmed with `y` (or added `--yes`).
- [ ] I checked the folder afterward to confirm the names look right.

## Organizing downloads (`scripts/organize_downloads.py`)

- [ ] I backed up my Downloads folder.
- [ ] I ran with `--dry-run` and checked the dated category folders.
- [ ] I ran without `--dry-run` and confirmed with `y` (or added `--yes`).
- [ ] I opened a dated folder and confirmed my files are inside.

## Filling forms (`scripts/fill_form.py`)

- [ ] I have an HTML form file and a JSON data file.
- [ ] The JSON keys match the form `name` attributes exactly.
- [ ] I ran the script and opened the output HTML in my browser.
- [ ] I reviewed the filled form before printing or saving.
- [ ] I did not put passwords or secrets in the JSON file.
- [ ] I did not submit the filled form to a website unless I intended to.

## Weekly habit

- [ ] First Saturday of the month: organize Downloads.
- [ ] Rename new downloads as needed.
- [ ] Back up important folders.

## Safety rules to memorize

1. Always `--dry-run` first.
2. Back up before changing anything.
3. The scripts never delete or overwrite your files.
4. Everything stays on your computer. Nothing goes to the cloud.

---

Printable area ends here. Keep this sheet by your desk.

Asdale Dynamics, LLC | beginner-friendly automation, locally and safely
