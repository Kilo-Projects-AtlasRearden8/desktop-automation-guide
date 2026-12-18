# Renaming Files in Bulk

Renaming files is one of the most common chores on a computer, and also one of
the most tedious. If you download photos from a camera, save bank statements
every month, or collect invoices for your small business, you have probably
faced a folder full of files named `IMG_4922.jpg`, `document.pdf`,
`download (1).pdf`, or `statement_01.pdf` with no idea which is which.

This guide shows you how to rename many files at once using a free script from
Asdale Dynamics, LLC. You will learn how to preview changes before they happen,
how to add numbers and dates to file names, how to avoid overwriting files by
accident, and how to build a repeatable renaming habit. Everything runs locally
on your computer -- nothing is uploaded, and no account is required.

## Why batch renaming matters

Renaming one file takes a few seconds. Renaming fifty files takes ten minutes.
Renaming fifty files every month takes two hours a year. That time is real, and
the fatigue is real too. After the tenth file, it is easy to mistype a name,
skip a file, or give two different files the same name.

Bad names also make files harder to find later. Six months from now, you will
not remember what `IMG_4922.jpg` was. You will remember `2026-07-04_beach.jpg`.

Batch renaming gives you three things:

1. **Speed.** A whole folder is renamed in a second.
2. **Consistency.** Every file follows the same pattern.
3. **Safety.** With dry-run mode, you see every change before it happens.

The scripts in this guide never overwrite existing files. If a new name would
collide with an existing file, the script adds `_1`, `_2`, and so on until it
finds a free name.

## Meet the rename script

The script is `scripts/rename_files.py`. Here is what it does:

* Looks at a folder you choose.
* Finds files matching a pattern you choose (for example, all `.jpg` files).
* Renames them according to a pattern you choose, using `{n}` for a counter.
* Previews everything first with `--dry-run`.
* Asks you to confirm before changing anything.

### Basic usage

```bash
python3 scripts/rename_files.py <folder> --pattern "*.jpg" \
    --replacement "photo_{n}.jpg" --dry-run
```

Replace `<folder>` with the path to your folder. The `--dry-run` flag means
"show me what you would do, but do not change anything."

Example output:

```
Found 12 matching file(s); 12 would be renamed.
  /home/you/Pictures/IMG_0001.jpg -> /home/you/Pictures/photo_001.jpg
  /home/you/Pictures/IMG_0002.jpg -> /home/you/Pictures/photo_002.jpg
  ...
Dry run complete. No files were changed.
```

If the preview looks right, run the same command without `--dry-run`:

```bash
python3 scripts/rename_files.py <folder> --pattern "*.jpg" \
    --replacement "photo_{n}.jpg"
```

The script will ask:

```
Rename 12 file(s)? [y/N]
```

Type `y` and press Enter. To skip the prompt, add `--yes`:

```bash
python3 scripts/rename_files.py <folder> --pattern "*.jpg" \
    --replacement "photo_{n}.jpg" --yes
```

## The `{n}` counter

The `{n}` placeholder is replaced with a counter that starts at 1 and increases
for each file, padded to three digits: `001`, `002`, `003`, and so on. This is
useful because it keeps files in order when they are sorted by name.

For example, renaming vacation photos:

```bash
python3 scripts/rename_files.py ~/Pictures/vacation --pattern "*.jpg" \
    --replacement "vacation_{n}.jpg"
```

Produces: `vacation_001.jpg`, `vacation_002.jpg`, `vacation_003.jpg`.

If you do not use `{n}`, every file gets the same name, and the script adds `_1`,
`_2`, etc. to avoid collisions. That is usually not what you want, so use `{n}`
when renaming more than one file.

## Real example: a nurse's pay stubs

Dylan Asdale, the founder of Asdale Dynamics, LLC, is a registered nurse turned
AI author. Before automating, he downloaded his pay stubs and shift PDFs every
pay period and renamed them one by one so they would sort correctly for tax
time.

Now he runs one command:

```bash
python3 scripts/rename_files.py ~/Downloads/paystubs --pattern "*.pdf" \
    --replacement "paystub_{n}.pdf"
```

This turns `download.pdf`, `download (1).pdf`, and `statement.pdf` into
`paystub_001.pdf`, `paystub_002.pdf`, `paystub_003.pdf`. The whole folder is
done in seconds, and the files sort chronologically by counter.

He does this every two weeks, right after payday. It takes under a minute, and
he never has to hunt for a pay stub when tax season arrives.

## Real example: photos from a phone

Phone photos often have names like `IMG_1234.JPG` or
`Screenshot_20260115.png`. To give them meaningful names:

```bash
python3 scripts/rename_files.py ~/Pictures/phone_import --pattern "*.jpg" \
    --replacement "trip_{n}.jpg"
```

Or for screenshots:

```bash
python3 scripts/rename_files.py ~/Pictures/screenshots --pattern "*.png" \
    --replacement "screenshot_{n}.png"
```

If you took photos at several events, you can rename each event's folder
separately: `birthday_001.jpg`, `hiking_001.jpg`, and so on. The names themselves
tell you what the photo is, without opening it.

## Patterns: which files get renamed

The `--pattern` flag uses a glob pattern, which is a simple way to match file
names:

| Pattern | Matches |
|---------|---------|
| `*` | All files |
| `*.jpg` | All files ending in `.jpg` |
| `*.pdf` | All PDF files |
| `invoice_*` | Files starting with `invoice_` |
| `*_final.*` | Files ending with `_final` and any extension |

The pattern is not case-sensitive on Windows or Mac, but it is case-sensitive on
Linux. If you have both `.jpg` and `.JPG` files on Linux and want both, run the
script twice with each pattern.

### Choosing a pattern

Start broad and narrow down. `*` matches everything, which is useful when you
want to rename every file in a folder. `*.pdf` matches only PDFs. `invoice_*`
matches only invoices.

If you are unsure, list the folder first:

```bash
ls ~/Downloads
```

Then pick a pattern that matches the files you want to change and nothing else.

## Avoiding overwrites

The rename script never replaces an existing file. Suppose you rename
`photo.jpg` to `vacation.jpg`, but `vacation.jpg` already exists in the folder.
Instead of overwriting it, the script renames your file to `vacation_1.jpg`. If
`vacation_1.jpg` also exists, it tries `vacation_2.jpg`, and so on.

This means running the script twice on the same folder is safe: the second run
will find files already renamed and either skip them or create numbered variants.

## Dry run is your friend

Always start with `--dry-run`. Read the preview line by line:

* Are the new names what you expected?
* Are files going to the right folder?
* Is the counter starting where you want?

If something looks wrong, change the `--replacement` value and dry-run again.
Only when the preview looks perfect do you run for real.

### Reading a dry-run preview

Here is how to read the output:

```
Found 3 matching file(s); 3 would be renamed.
  /home/you/Pictures/IMG_0001.jpg -> /home/you/Pictures/vacation_001.jpg
  /home/you/Pictures/IMG_0002.jpg -> /home/you/Pictures/vacation_002.jpg
  /home/you/Pictures/IMG_0003.jpg -> /home/you/Pictures/vacation_003.jpg
Dry run complete. No files were changed.
```

The left side is the current file. The right side is what it will become. The
arrow `->` means "will be renamed to." If any line looks wrong -- a typo in the
name, the wrong folder, a missing zero -- fix the `--replacement` and dry-run
again.

## Confirmation prompt

Without `--yes`, the script asks you to confirm before renaming anything:

```
Rename 12 file(s)? [y/N]
```

Type `y` or `yes` to proceed. Anything else cancels. This is a deliberate
speed bump: it forces you to look at the screen and agree before files change.

If you press Enter without typing anything, the answer is "no" and nothing
happens. Your files stay exactly as they are.

## Verbose mode

Add `-v` or `--verbose` to see extra detail:

```bash
python3 scripts/rename_files.py ~/Downloads --pattern "*.pdf" \
    --replacement "doc_{n}.pdf" --dry-run -v
```

This is mostly useful if you are troubleshooting or just want to watch the
script work line by line.

## Common naming patterns

Here are copy-paste-ready patterns for common situations:

**Photos from an event:**
```bash
--replacement "wedding_{n}.jpg"
```

**Documents by date (add the date yourself):**
```bash
--replacement "2026-12-18_receipt_{n}.pdf"
```

**Screenshots:**
```bash
--replacement "screen_{n}.png"
```

**Downloaded installers:**
```bash
--replacement "installer_{n}.exe"
```

**Bank statements:**
```bash
--replacement "statement_{n}.pdf"
```

**Tax documents:**
```bash
--replacement "tax_2026_{n}.pdf"
```

You type the date or prefix yourself; the script handles the counter and the
safety checks.

## Step-by-step: your first batch rename

Let us walk through a complete example from start to finish.

### Step 1: Make a practice folder

```bash
mkdir -p ~/rename-practice
cd ~/rename-practice
touch IMG_0001.jpg IMG_0002.jpg IMG_0003.jpg memo.pdf notes.pdf
```

### Step 2: Preview the changes

```bash
python3 /path/to/desktop-automation-guide/scripts/rename_files.py \
    ~/rename-practice --pattern "*.jpg" --replacement "trip_{n}.jpg" --dry-run
```

You should see three files renamed to `trip_001.jpg`, `trip_002.jpg`,
`trip_003.jpg`.

### Step 3: Run for real

```bash
python3 /path/to/desktop-automation-guide/scripts/rename_files.py \
    ~/rename-practice --pattern "*.jpg" --replacement "trip_{n}.jpg"
```

Confirm with `y`.

### Step 4: Check the results

```bash
ls ~/rename-practice
```

You should see `trip_001.jpg`, `trip_002.jpg`, `trip_003.jpg`, `memo.pdf`,
`notes.pdf`. The PDFs were untouched because the pattern only matched `.jpg`
files.

### Step 5: Try a second pattern on the same folder

```bash
python3 /path/to/desktop-automation-guide/scripts/rename_files.py \
    ~/rename-practice --pattern "*.pdf" --replacement "note_{n}.pdf"
```

Confirm with `y`. Now `memo.pdf` and `notes.pdf` become `note_001.pdf` and
`note_002.pdf`.

## Combining rename with organize

The rename script works well with the organize script
(`scripts/organize_downloads.md`). A typical workflow:

1. `organize_downloads.py` -- move files into dated category folders.
2. `rename_files.py` -- inside each folder, give files consistent names.

For example, after organizing:

```bash
python3 scripts/rename_files.py ~/Downloads/2026-12-18_images --pattern "*.jpg" \
    --replacement "photo_{n}.jpg"
```

Now your images are both sorted and named consistently.

## Troubleshooting

**Nothing was renamed.**
Check that the pattern matches files in the folder. `*.jpg` does not match
`.JPG` on Linux. List the folder with `ls` to see the actual names.

**The script asked to confirm but I want to skip it.**
Add `--yes` after you have dry-run successfully at least once.

**A file got `_1` added to its name.**
That means the destination name already existed. The script protects you from
overwriting files.

**Permission denied.**
Make sure you own the folder and files, or run the command with appropriate
permissions. Never run these scripts as administrator unless you need to.

**Python command not found.**
On Windows, try `python` instead of `python3`. If neither works, install Python
3 from python.org and check "Add Python to PATH" during installation.

**I renamed the wrong files.**
The script does not have an undo button. That is why dry-run and backups matter.
Restore from the backup you made before running, or rename the files back by
hand.

## Naming habits that last

Good file names make your life easier later. A few habits that help:

* Use dates at the start: `2026-12-18_paystub.pdf` sorts correctly in any folder.
* Avoid spaces: use underscores or dashes instead (`pay_stub.pdf`, not `pay stub.pdf`).
* Keep names short but descriptive: `shift_schedule_dec.pdf` beats `document.pdf`.
* Do not start names with special characters like `.` or `-`.
* Be consistent: pick one pattern and stick with it for a kind of file.

## Where to go next

* **[Organizing downloads](organizing-downloads.md)** shows how to move files
  out of your Downloads folder into tidy dated folders -- a great companion to
  renaming.
* **[Filling forms](filling-forms.md)** shows how to fill out a local HTML form
  without sending anything to the internet.
* **[Getting started](getting-started.md)** covers installation and safety habits.
* Print the **[starter checklist](checklist.md)** to keep beside your computer.

## Remember

* Always `--dry-run` first.
* Back up your folder before a big rename.
* The script never overwrites files -- it adds `_1`, `_2` instead.
* Everything stays on your computer. Nothing goes to the cloud.

This guide is published by Asdale Dynamics, LLC, an Indiana company making
beginner-friendly tools and education. Start small, stay safe, and enjoy the
time you get back.

## Appendix A: renaming walkthroughs for common situations

### Situation 1: vacation photos

You have a folder `~/Pictures/beach_trip` with `IMG_0041.jpg`, `IMG_0042.jpg`,
`IMG_0043.jpg`. You want them named `beach_2026_001.jpg`, etc.

```bash
python3 scripts/rename_files.py ~/Pictures/beach_trip --pattern "*.jpg" \
    --replacement "beach_2026_{n}.jpg" --dry-run
```

Check the preview, then run for real:

```bash
python3 scripts/rename_files.py ~/Pictures/beach_trip --pattern "*.jpg" \
    --replacement "beach_2026_{n}.jpg"
```

### Situation 2: monthly bank statements

Your statements are `statement.pdf`, `statement (1).pdf`, `statement (2).pdf`.
You want `bank_statement_2026_12_{n}.pdf`:

```bash
python3 scripts/rename_files.py ~/Documents/bank --pattern "*.pdf" \
    --replacement "bank_statement_2026_12_{n}.pdf" --dry-run
```

### Situation 3: screenshots for a blog post

You took ten screenshots named `Screenshot_20260115.png`, etc. You want
`blog_image_{n}.png`:

```bash
python3 scripts/rename_files.py ~/Pictures/screenshots --pattern "*.png" \
    --replacement "blog_image_{n}.png" --dry-run
```

## Appendix B: naming conventions cheat sheet

| Good name | Why it works |
|-----------|--------------|
| `2026-12-18_paystub.pdf` | Date first sorts chronologically |
| `pay_stub_december.pdf` | Underscores instead of spaces |
| `shift_schedule_night.pdf` | Descriptive but short |
| `invoice_acme_001.pdf` | Vendor + document + counter |

| Bad name | Why avoid it |
|----------|--------------|
| `document.pdf` | Not descriptive |
| `my document.pdf` | Spaces break some command-line tools |
| `final_v2_REALLYFINAL.pdf` | Hard to sort and understand |
| `.hidden.pdf` | Leading dot hides the file on Mac/Linux |

## Appendix C: FAQ for renaming

**Q: Can I rename files in subfolders too?**
A: The script only looks at files directly in the folder you name, not inside
subfolders. Point the script at each subfolder separately.

**Q: What happens if I run the same rename command twice?**
A: Files already renamed will not match the new pattern (their names changed),
so they are skipped. New files get renamed. Name collisions get `_1`, `_2`.

**Q: Can I rename folders, not just files?**
A: No. This script renames files only.

**Q: Does the counter reset each time?**
A: Yes. It always starts at 1 for the files matched in that run.

**Q: Can I use letters instead of numbers?**
A: Not with `{n}`. The counter is numeric. If you need letters, rename manually
or edit the script.

## Appendix D: safety reminders specific to renaming

* The preview shows every `old -> new` pair. Read them all before confirming.
* Names are never overwritten; collisions get `_1`, `_2`, and so on.
* Back up the folder before a large rename.
* There is no undo. Restore from backup if needed.

This guide is published by Asdale Dynamics, LLC.


## Appendix B: scenario library - real renaming situations

### Situation 1: vacation photos

You have a folder `~/Pictures/beach_trip` with `IMG_0041.jpg`, `IMG_0042.jpg`,
`IMG_0043.jpg`. You want them named `beach_2026_001.jpg`, etc.

```bash
python3 scripts/rename_files.py ~/Pictures/beach_trip --pattern "*.jpg" \
    --replacement "beach_2026_{n}.jpg" --dry-run
```

Check the preview, then run for real:

```bash
python3 scripts/rename_files.py ~/Pictures/beach_trip --pattern "*.jpg" \
    --replacement "beach_2026_{n}.jpg"
```

### Situation 2: monthly bank statements

Your statements are `statement.pdf`, `statement (1).pdf`, `statement (2).pdf`.
You want `bank_statement_2026_12_{n}.pdf`:

```bash
python3 scripts/rename_files.py ~/Documents/bank --pattern "*.pdf" \
    --replacement "bank_statement_2026_12_{n}.pdf" --dry-run
```

### Situation 3: screenshots for a blog post

You took ten screenshots named `Screenshot_20260115.png`, etc. You want
`blog_image_{n}.png`:

```bash
python3 scripts/rename_files.py ~/Pictures/screenshots --pattern "*.png" \
    --replacement "blog_image_{n}.png" --dry-run
```

### Situation 4: a nurse's shift PDFs

Dylan Asdale, founder of Asdale Dynamics, LLC, downloads his shift schedules and
pay stubs every pay period. He renames them:

```bash
python3 scripts/rename_files.py ~/Downloads/paystubs --pattern "*.pdf" \
    --replacement "paystub_{n}.pdf"
```

This turns `download.pdf`, `download (1).pdf`, and `statement.pdf` into
`paystub_001.pdf`, `paystub_002.pdf`, `paystub_003.pdf`. The files sort by
counter, so tax season is faster.

## Appendix C: advanced tips

### Renaming by date yourself

The script does not add dates automatically. Type the date into the replacement:

```bash
--replacement "2026-12-18_receipt_{n}.pdf"
```

This keeps files sorted by date when you list the folder.

### Renaming many folders in sequence

If you have several event folders, run the script once per folder with a
different prefix:

```bash
python3 scripts/rename_files.py ~/Pictures/birthday --pattern "*.jpg" \
    --replacement "birthday_{n}.jpg"
python3 scripts/rename_files.py ~/Pictures/hiking --pattern "*.jpg" \
    --replacement "hiking_{n}.jpg"
```

### What {n} does not do

The counter starts at 1 for each run. It does not remember previous runs. If you
want continuous numbering across runs, track the last number yourself.

## Appendix D: FAQ for renaming

**Q: Can I rename files in subfolders too?**
A: The script only looks at files directly in the folder you name, not inside
subfolders. Point the script at each subfolder separately.

**Q: What happens if I run the same rename command twice?**
A: Files already renamed will not match the new pattern (their names changed),
so they are skipped. New files get renamed. Name collisions get `_1`, `_2`.

**Q: Can I rename folders, not just files?**
A: No. This script renames files only.

**Q: Does the counter reset each time?**
A: Yes. It always starts at 1 for the files matched in that run.

**Q: Can I use letters instead of numbers?**
A: Not with `{n}`. The counter is numeric.

## Appendix E: safety reminders specific to renaming

* The preview shows every `old -> new` pair. Read them all before confirming.
* Names are never overwritten; collisions get `_1`, `_2`, and so on.
* Back up the folder before a large rename.
* There is no undo. Restore from backup if needed.

This guide is published by Asdale Dynamics, LLC.


## Appendix F: troubleshooting deep dive

### The script reports zero matching files

This usually means the pattern does not match anything in the folder. List the
folder to see actual names:

```bash
ls ~/Downloads
```

If your files are `photo.JPG` (uppercase) and your pattern is `*.jpg`, Linux
will not match them. Run twice:

```bash
python3 scripts/rename_files.py ~/Downloads --pattern "*.jpg" --replacement "pic_{n}.jpg"
python3 scripts/rename_files.py ~/Downloads --pattern "*.JPG" --replacement "pic_{n}.jpg"
```

### The confirmation prompt never appears

If you added `--yes`, the prompt is skipped on purpose. Remove `--yes` to see
the prompt again.

### Files got `_1` appended

A destination name already existed. This is the safety system working: the
script refuses to overwrite, so it numbers the file instead. Check the folder
and decide whether to keep both files or rename manually.

### Permission denied

You do not own the files or folder, or macOS is blocking access to Downloads.
Fix ownership, or grant your terminal access in System Settings > Privacy &
Security > Files and Folders.

## Appendix G: quick reference card

| Task | Command |
|------|---------|
| Preview renames | `--dry-run` |
| Run for real | omit `--dry-run` |
| Skip confirmation | `--yes` |
| Extra detail | `-v` |
| Counter placeholder | `{n}` |
| Collision safety | `_1`, `_2`, ... added automatically |

Back up first. Dry-run always. Nothing goes to the cloud.

This guide is published by Asdale Dynamics, LLC.

