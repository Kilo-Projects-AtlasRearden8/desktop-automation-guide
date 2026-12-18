# Getting Started with Desktop Automation

Welcome to the Asdale Dynamics beginner's guide to automating repetitive desktop
tasks. This manual walks you through everything you need to rename files, move
your downloads into tidy folders, and fill out forms -- all with free tools
already on your computer, no subscriptions, and nothing sent to the cloud.

If you have ever spent a Friday evening renaming thirty downloaded files one by
one, or dragged files out of your Downloads folder by hand, or typed your name
and address into the same web form for the tenth time this month, this guide is
for you. You do not need to be a programmer. You do not need to have written a
single line of code before. You just need a computer and about thirty minutes
to follow along.

This guide is written by Asdale Dynamics, LLC, a small Indiana company focused on
beginner-friendly AI education, books, and practical tools. Our style is plain
English, step by step, never condescending -- like a friend explaining something
over coffee. Everything here is local-first: your files stay on your computer,
and none of the scripts in this guide send data anywhere.

## What this guide covers

This manual has four main parts, and you can read them in any order:

1. **[Getting started](getting-started.md)** (this page): install Python, run
   your first script safely, and learn the safety habits that protect your files.
2. **[Renaming files](renaming-files.md)**: batch-rename photos, documents, and
   downloads with a single command.
3. **[Organizing downloads](organizing-downloads.md)**: move your Downloads
   folder into dated folders by category -- images, documents, archives, and
   more.
4. **[Filling forms](filling-forms.md)**: fill out a local HTML form with values
   from a file, so you can practice form filling without submitting anything to
   the internet.

You will also find a **[printable starter checklist](checklist.md)** you can
print and keep by your desk, plus a static HTML version of this manual in the
`static/` folder if you prefer reading in a browser.

## The philosophy: safety first

Automation is powerful, and power tools demand respect. The single most important
habit in this guide is this: **always preview before you change anything.**

Every script in this manual supports a `--dry-run` flag. When you use it, the
script shows you exactly what it *would* do -- which files would be renamed,
moved, or filled -- without touching a single file. Only when you are happy with
the preview do you run the script for real.

Here is the safety checklist we recommend every time:

1. **Back up first.** Copy the folder you are about to work on to a different
   location (an external drive, another folder, or a cloud backup you trust).
   A five-second copy saves an hour of frustration.
2. **Run with `--dry-run` first.** Read the preview carefully. Do the proposed
   names look right? Are files going to the folders you expect?
3. **Run on a small test set.** Try the script on a folder with two or three
   files you do not mind losing before you run it on your whole Downloads
   folder.
4. **Use `--yes` only after you trust the script.** The `--yes` flag skips the
   confirmation prompt. Skip the prompt only once you have run the script a few
   times and know exactly what it does.
5. **Keep scripts local.** These scripts only read and write files on your own
   computer. They never upload anything, and they never require an internet
   connection.

None of the scripts in this guide will delete your files. Renaming and moving
change where a file lives or what it is called, but the file itself remains.
Even so, back up before you start. It is a good habit that pays off for the rest
of your computing life.

## Why automate?

The average person spends hours every year on repetitive desktop chores:

* Renaming downloaded photos one at a time so they have useful names.
* Dragging files out of Downloads into month folders.
* Typing the same name, email, and address into online forms.

Those minutes add up. More importantly, repetitive manual work is where mistakes
happen -- a file named `IMG_4922.jpg` gets saved over another `IMG_4922.jpg`, a
receipt gets dropped in the wrong folder, a form gets submitted with a typo.

Automation does not make you lazy. It makes you consistent. A script does the
same thing every time, never gets tired, and never skips step three because it
is late in the day. For people with low energy or attention challenges --
including many ADHD-friendly workflows -- having a written, repeatable process
reduces the mental load of starting and finishing a task.

This manual is designed for exactly that: clear steps, copy-paste commands, and
a printable checklist so you never have to wonder "what do I do next?"

## Who this guide is for

This guide was written with a few specific people in mind:

* **The nurse working night shifts** who downloads pay stubs and shift PDFs and
  needs them named and filed before tax season.
* **The teacher** who collects permission slips, lesson plans, and handouts and
  wants them organized without spending Sunday evening on it.
* **The small author** promoting a book who fills out the same event and
  newsletter forms again and again.
* **Anyone who feels overwhelmed by a messy Downloads folder** and wants a
  repeatable way to tame it.

You do not need a technical background. If you can open a folder, copy a file,
and type a command, you can use this guide.

## What you need

You need three things, and all of them are free:

1. **A computer.** Windows, Mac, or Linux all work. The scripts in this guide are
   written in Python, which runs on all three.
2. **Python 3.** Version 3.8 or newer. Most Macs and Linux computers come with
   Python already. Windows does not, but it is a free download.
3. **A text editor.** Notepad (Windows), TextEdit (Mac, in plain-text mode), or
   any editor you like. You will not be writing code from scratch -- you will be
   running commands and editing small files.

That is it. No paid software, no subscriptions, no cloud accounts.

### Installing Python

**Windows:** Go to python.org, download the latest Python 3 installer, and run
it. During installation, check the box that says **"Add Python to PATH"** -- this
is important, because it lets you run Python from any command prompt. Click
Install Now.

**Mac:** Open Terminal and type `python3 --version`. If you see a version number
like 3.9.x or 3.11.x, you already have Python 3. If not, install it from
python.org or with Homebrew (`brew install python@3`).

**Linux:** Open a terminal and type `python3 --version`. Most distributions
include Python 3 by default. If not, install it with your package manager, for
example `sudo apt install python3` on Ubuntu.

### Check that Python works

Open a terminal or command prompt and type:

```bash
python3 --version
```

You should see something like `Python 3.11.x`. On some Windows computers the
command is `python` instead of `python3`; if `python3` is not found, try `python
--version`.

If you get an error saying the command was not found, Python is not installed or
not on your PATH. Re-run the installer and make sure "Add Python to PATH" is
checked.

## Getting the guide

You are reading this guide inside the Asdale Dynamics desktop-automation-guide
folder. The folder looks like this:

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
    └── index.html
```

You do not need to understand every file yet. The ones you will use most are:

* `scripts/rename_files.py` -- renames files in a folder
* `scripts/organize_downloads.py` -- moves files into dated folders
* `scripts/fill_form.py` -- fills out a local HTML form
* `scripts/templates/practice_form.html` -- a practice form to fill out
* `scripts/templates/practice_form.json` -- example data for the form

## Your first dry run

Let us run a script together so you can see how it feels. We will use a dummy
folder so nothing important changes.

Open a terminal and create a practice folder:

```bash
mkdir -p ~/desktop-automation-practice
cd ~/desktop-automation-practice
touch vacation.jpg party.jpg receipt.pdf
```

Now run the rename script in dry-run mode:

```bash
python3 /path/to/desktop-automation-guide/scripts/rename_files.py ~/desktop-automation-practice --pattern "*.jpg" \
    --replacement "trip_{n}.jpg" --dry-run
```

You will see output like:

```
Found 2 matching file(s); 2 would be renamed.
  /home/you/desktop-automation-practice/vacation.jpg -> /home/you/desktop-automation-practice/trip_001.jpg
  /home/you/desktop-automation-practice/party.jpg -> /home/you/desktop-automation-practice/trip_002.jpg
Dry run complete. No files were changed.
```

Notice what happened: the script previewed the changes but did not rename
anything. Your original files are still `vacation.jpg` and `party.jpg`.

Now run it for real:

```bash
python3 /path/to/desktop-automation-guide/scripts/rename_files.py ~/desktop-automation-practice --pattern "*.jpg" \
    --replacement "trip_{n}.jpg"
```

The script will ask you to confirm. Type `y` and press Enter. It will rename the
two files to `trip_001.jpg` and `trip_002.jpg`.

If you want to skip the confirmation prompt (useful once you trust the script),
add `--yes`:

```bash
python3 /path/to/desktop-automation-guide/scripts/rename_files.py ~/desktop-automation-practice --pattern "*.pdf" \
    --replacement "doc_{n}.pdf" --yes
```

The `{n}` placeholder is replaced with a counter starting at 1, padded with zeros
(`001`, `002`, `003`). If a destination name already exists, the script adds
`_1`, `_2`, and so on so nothing gets overwritten.

## How the scripts are organized

All four scripts share the same design, so once you learn one, you know them all:

* **`--dry-run`** previews changes without touching files. Always run this first.
* **`--yes`** skips the confirmation prompt. Use it only after a successful dry run.
* **`-v` or `--verbose`** shows extra detail about what the script is doing.
* Every script works only on your local files. Nothing is uploaded.

The scripts also share a helper file, `scripts/common.py`, which handles safety
checks, unique filenames, and confirmation prompts. You do not need to edit it,
but it is there if you want to look under the hood.

## The tests folder

This guide includes automated tests in the `tests/` folder. They verify that the
scripts behave correctly without changing any of your real files. You can run
them anytime to make sure everything works:

```bash
python3 -m pytest tests -q
```

If all tests pass, you are good to go. The tests run offline and do not touch
the internet.

## Common patterns you will see

### The Downloads folder problem

Your Downloads folder is the most common place for clutter to build up. Every
browser dump file there: installers, PDFs, photos, zip files. The two most useful
scripts for this folder are:

1. `organize_downloads.py` -- moves everything into dated folders by category.
2. `rename_files.py` -- gives files meaningful names instead of `download (1).pdf`.

We recommend running organize first, then rename within each category folder if
you want names to match.

### Naming files consistently

Good file names make your life easier later. A few habits that help:

* Use dates at the start: `2026-12-18_paystub.pdf` sorts correctly in any folder.
* Avoid spaces: use underscores or dashes instead (`pay_stub.pdf`, not `pay stub.pdf`).
* Keep names short but descriptive: `shift_schedule_dec.pdf` beats `document.pdf`.
* Do not start names with special characters like `.` or `-`.

### Practice files vs. real files

Until you are comfortable, keep a "practice" folder with copies of unimportant
files. Run your scripts there first. Once the preview looks right, run on the
real folder with a backup made.

## A day in the life: how this fits together

Here is a realistic example of how one person uses these scripts in a single
week.

**Monday:** You download three pay stubs from your employer's portal. They land
in Downloads as `download.pdf`, `download (1).pdf`, and `download (2).pdf`. You
run:

```bash
python3 scripts/organize_downloads.py ~/Downloads --dry-run
```

The preview shows them moving to `2026-12-18_documents/`. You run it for real.

**Tuesday:** Inside `2026-12-18_documents/`, you rename them:

```bash
python3 scripts/rename_files.py ~/Downloads/2026-12-18_documents --pattern "*.pdf" \
    --replacement "paystub_{n}.pdf" --dry-run
```

The preview looks right. You confirm, and now they are `paystub_001.pdf`,
`paystub_002.pdf`, `paystub_003.pdf`.

**Wednesday:** You sign up for a library event online. The form asks for your
name, email, and library card number. You keep a `my_info.json` file and fill a
practice copy locally first:

```bash
python3 scripts/fill_form.py my_info.json practice_form.html filled.html
```

You check the filled form for typos, then type into the real website.

**Saturday morning:** It is the first Saturday of the month. You run:

```bash
python3 scripts/organize_downloads.py ~/Downloads --yes
```

Everything downloaded this month moves into dated folders. Ten minutes of work,
done.

This is not a big change. It is a few small habits that add up to hours saved.

## Troubleshooting installation

**`python3` not found on Windows.**
Try `python --version` instead. If neither works, download Python 3 from
python.org and run the installer. During installation, check "Add Python to PATH"
so you can run Python from any command prompt.

**`python3` not found on Mac.**
Install Python 3 from python.org, or install Homebrew first (`/bin/bash
-c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"`)
then `brew install python@3`.

**`python3` not found on Linux.**
Install it with your package manager. On Ubuntu or Debian:
`sudo apt update && sudo apt install python3`. On Fedora:
`sudo dnf install python3`.

**"No module named pytest" when running tests.**
Install pytest: `pip install pytest` or `pip3 install pytest`. Then run
`python3 -m pytest tests -q` again.

**Permission denied when moving files.**
Make sure you own the files and folder. On macOS, the Downloads folder is
protected; grant your terminal access in System Settings > Privacy & Security >
Files and Folders.

## Where to go next

* Read **[Renaming files](renaming-files.md)** for a deep dive on batch renaming
  photos, downloads, and documents.
* Read **[Organizing downloads](organizing-downloads.md)** to tame a messy
  Downloads folder once and for all.
* Read **[Filling forms](filling-forms.md)** to practice filling out forms
  locally, with nothing sent to the internet.
* Print the **[starter checklist](checklist.md)** and keep it by your computer.

## Questions and support

This manual is published by Asdale Dynamics, LLC. If something is unclear, the
answer is usually to slow down, run with `--dry-run`, and read the preview
carefully. Automation works best when you treat it like any other new habit:
start small, stay safe, and build up one step at a time.

Happy automating.

## Appendix A: a full month of automation, week by week

Here is what a typical month looks like once you have the habit.

**Week 1:** You download your first pay stub. You run organize on Downloads, then
rename the pay stub inside the dated documents folder. Total time: two minutes.

**Week 2:** You download photos from a weekend trip. You create a
`~/Pictures/trip` folder, copy the photos there, and rename them
`trip_001.jpg`, `trip_002.jpg`, and so on. Total time: one minute.

**Week 3:** You sign up for two newsletters and a library event. You fill a
practice form locally for each, check for typos, then type into the real
websites. Total time: five minutes.

**Week 4:** It is the last Saturday of the month. You run organize on Downloads
again. Everything from the month moves into dated folders. You back up the
dated folders to an external drive. Total time: three minutes.

Eleven minutes all month, and your files stay organized without you thinking
about it.

## Appendix B: accessibility and ADHD-friendly tips

Automation helps most when starting a task is the hardest part. These tips keep
the friction low:

* Keep one cheat sheet next to your computer with the three commands you use
  most. Print the starter checklist and tape it to your monitor.
* Do one folder at a time. Do not try to organize Downloads, rename Photos, and
  fill forms all in one sitting.
* Use the same time each week (for example, Saturday morning with coffee) so the
  habit anchors to something you already do.
* If a step feels confusing, stop and dry-run again. There is no penalty for
  previewing as many times as you need.
* Celebrate small wins. Renaming twenty files in one command is a real
  accomplishment.

## Appendix C: FAQ

**Q: Do I need to know programming?**
A: No. You copy and paste commands, and you edit small text files. The scripts
are already written for you.

**Q: Will this delete my files?**
A: No. The scripts rename and move files. They never delete anything.

**Q: Can I undo a rename?**
A: There is no undo button. That is why you back up first and dry-run every
time. If something goes wrong, restore from your backup.

**Q: Does this work offline?**
A: Yes. Everything runs on your computer with no internet connection.

**Q: Can I use this on a work computer?**
A: Yes, as long as you are allowed to install Python and run scripts. Do not
automate folders containing sensitive work data without checking with your IT
department first.

**Q: What if I make a typo in a JSON data file?**
A: The script will report an error and not create the output file. Fix the typo
and run again. Nothing is harmed.

## Appendix D: where the scripts live

| File | What it does |
|------|--------------|
| `scripts/rename_files.py` | Renames files in a folder with a counter |
| `scripts/organize_downloads.py` | Moves files into dated category folders |
| `scripts/fill_form.py` | Fills a local HTML form from a JSON data file |
| `scripts/common.py` | Shared safety helpers used by all scripts |
| `scripts/templates/practice_form.html` | A practice HTML form |
| `scripts/templates/practice_form.json` | Example data for the practice form |
| `tests/test_automation.py` | Automated tests that verify the scripts |
| `docs/checklist.md` | Printable starter checklist |
| `static/index.html` | Static HTML version of this manual |

## Final reminder

Start with one folder. Run one dry run. Back up first. Everything stays on your
computer, and nothing goes to the cloud. This guide is published by Asdale
Dynamics, LLC. Take it one step at a time, and enjoy the time you get back.


## Appendix E: scenario library - real people, real folders

Here are four realistic situations drawn from everyday life. Names are
examples, but the tasks are ones real people do every week.

### Scenario 1: Maria, a medical receptionist

Maria works at a clinic and downloads insurance forms, patient handouts, and
schedule PDFs every day. Her Downloads folder had 800 files before she started.
Now she runs organize every Friday afternoon:

```bash
python3 scripts/organize_downloads.py ~/Downloads --yes
```

The files move into `2026-12-..._documents/` folders. When a patient asks for a
form from last month, Maria opens the right dated folder and finds it in
seconds instead of ten minutes of scrolling.

### Scenario 2: James, a part-time reseller

James sells books online and downloads sale reports, shipping labels, and
listing photos. He renames his photos so they match his inventory:

```bash
python3 scripts/rename_files.py ~/Pictures/listings --pattern "*.jpg" \
    --replacement "listing_{n}.jpg" --dry-run
```

Now `IMG_4922.jpg` becomes `listing_001.jpg`, and he knows exactly which photo
goes with which listing.

### Scenario 3: Priya, a graduate student

Priya downloads research papers as PDFs. They all land in Downloads as
`paper.pdf`, `paper (1).pdf`, and so on. She organizes them into dated folders
and renames them:

```bash
python3 scripts/rename_files.py ~/Downloads/2026-11-25_documents --pattern "*.pdf" \
    --replacement "research_{n}.pdf"
```

Her literature review folder is now searchable by name instead of by guesswork.

### Scenario 4: Robert, retired and organizing family photos

Robert scans old family photos and names them `scan001.jpg`, `scan002.jpg`. He
wants them named by year and event:

```bash
python3 scripts/rename_files.py ~/Pictures/scans --pattern "*.jpg" \
    --replacement "1998_reunion_{n}.jpg"
```

He does one folder per event, and his photo collection is finally organized.

## Appendix F: keeping the habit going

Automation is a habit, not a one-time project. Here is how to keep it going:

1. **Pick one day a week.** Friday afternoon or Saturday morning works well.
2. **Run the same two commands.** Organize Downloads, then rename anything that
   needs it.
3. **Back up once a month.** Copy your organized folders to an external drive.
4. **Print the checklist.** Keep `docs/checklist.md` by your computer and check
   items off as you go.
5. **Be patient with yourself.** The first time takes ten minutes. The second
   time takes two. By the tenth time, it is automatic.

## Appendix G: version and support

This manual is published by Asdale Dynamics, LLC, an Indiana company formed in
October 2026 focused on beginner-friendly AI education, books, and practical
tools. Credit goes to Asdale Dynamics, LLC throughout this guide.

If a step is unclear, run with `--dry-run`, read the preview, and try again.
Start small, stay safe, and enjoy the time you get back.

