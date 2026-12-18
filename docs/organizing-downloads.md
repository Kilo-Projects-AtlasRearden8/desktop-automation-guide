# Organizing Your Downloads Folder

The Downloads folder is where clutter goes to hide. Every browser drops files
there: installers, PDFs, photos, zip archives, email attachments. Over months
and years it becomes a jumbled pile where nothing is easy to find. You know the
file is in there somewhere -- a tax form, a concert ticket, a recipe -- but
finding it means scrolling through hundreds of icons.

This guide shows you how to organize your Downloads folder automatically, using
a free script from Asdale Dynamics, LLC. The script moves your files into dated
folders sorted by category -- images, documents, archives, audio, video, and
more. Everything runs locally on your computer. Nothing is uploaded. Nothing is
deleted.

## Why Downloads folders get messy

Downloads are temporary by design. A file lands there because you needed it
once: a boarding pass, a manual, a coupon. But "temporary" often becomes
permanent. The folder grows until it holds thousands of files with names like
`download (4).pdf` or `file_2387.zip`.

A messy Downloads folder costs you in three ways:

1. **Time.** You spend minutes hunting for a file you know you downloaded.
2. **Stress.** You worry you missed something important buried in the pile.
3. **Duplicates.** You download the same file twice because you could not find
   the first copy.

Organizing the folder once helps. Organizing it on a schedule -- say, the first
Saturday of every month -- keeps it manageable forever.

## Meet the organize script

The script is `scripts/organize_downloads.py`. Here is what it does:

* Looks at a folder you choose (usually `~/Downloads`).
* Looks at every file in that folder.
* Figures out each file's category by its extension (`.jpg` = images, `.pdf` =
  documents, `.zip` = archives, and so on).
* Creates a dated folder like `2026-12-18_images` and moves the file into it.
* Previews everything first with `--dry-run`.
* Asks you to confirm before moving anything.

Files are never overwritten. If a file with the same name already exists in the
destination folder, the script adds `_1`, `_2`, and so on.

### Basic usage

```bash
python3 scripts/organize_downloads.py ~/Downloads --dry-run
```

Example output:

```
Found 47 file(s); 47 would be moved into dated folders.
  /home/you/Downloads/vacation.jpg -> /home/you/Downloads/2026-12-18_images/vacation.jpg
  /home/you/Downloads/tax_form.pdf -> /home/you/Downloads/2026-12-18_documents/tax_form.pdf
  /home/you/Downloads/installer.zip -> /home/you/Downloads/2026-12-18_archives/installer.zip
Dry run complete. No files were changed.
```

If the preview looks right, run without `--dry-run`:

```bash
python3 scripts/organize_downloads.py ~/Downloads
```

Confirm with `y`, or add `--yes` to skip the prompt:

```bash
python3 scripts/organize_downloads.py ~/Downloads --yes
```

## Categories the script recognizes

The script sorts files into these categories:

| Category | Extensions |
|----------|------------|
| images | .jpg, .jpeg, .png, .gif, .bmp, .webp, .svg, .ico, .tiff |
| documents | .pdf, .doc, .docx, .xls, .xlsx, .ppt, .pptx, .txt, .rtf, .odt, .csv |
| archives | .zip, .rar, .7z, .tar, .gz, .bz2, .iso, .dmg |
| audio | .mp3, .wav, .flac, .aac, .ogg, .m4a |
| video | .mp4, .mov, .avi, .mkv, .wmv, .flv, .webm |
| scripts | .py, .js, .ts, .sh, .bat, .ps1, .rb, .pl |
| installers | .exe, .msi, .pkg, .deb, .rpm, .appimage |
| other | anything else |

Files with extensions not on the list go into an `other` folder, so nothing is
left behind or deleted.

### Why categories matter

Putting all files in one dated folder is better than a flat pile, but splitting
by category is better still. When you need a PDF from three months ago, you go
straight to the documents folder for that date. You do not wade through photos
and installers to find it.

## Dated folders

Each run creates folders named with today's date and the category, like:

```
2026-12-18_images/
2026-12-18_documents/
2026-12-18_archives/
```

The date is the date you run the script, not the date the file was created. This
makes it easy to see when you last organized: the newest dated folder holds the
most recent batch.

If you run the script again tomorrow, it creates `2026-12-19_images/`, and so
on. Over time your Downloads folder fills with neat dated folders instead of a
flat pile of files.

### What happens if you run the script twice on the same day

If you run the script twice on the same day, both runs use the same dated
folders (for example, `2026-12-18_images/`). Newly downloaded files since the
first run move into the same folders. The script avoids name collisions, so if
`vacation.jpg` is already in `2026-12-18_images/`, a second `vacation.jpg`
becomes `vacation_1.jpg`. Nothing is overwritten.

## Real example: a small business owner

Imagine you sell handmade items online and download order PDFs, shipping labels,
and product photos every week. Your Downloads folder has:

```
order_1042.pdf
shipping_label.png
receipt_229.zip
IMG_5581.jpg
craft_supplies.xlsx
```

Running the organize script produces:

```
2026-12-18_documents/
  order_1042.pdf
  receipt_229.zip
  craft_supplies.xlsx
2026-12-18_images/
  shipping_label.png
  IMG_5581.jpg
```

At tax time, you open the documents folder for the right date and everything is
there. You do not open Downloads and scroll past two hundred files.

## Real example: a nurse's shift PDFs

Dylan Asdale, founder of Asdale Dynamics, LLC, used to download his shift
schedules and pay stubs into one Downloads folder and dig through them at the
end of each month. Now he runs:

```bash
python3 scripts/organize_downloads.py ~/Downloads --yes
```

on the first Saturday of every month. The script files everything into dated
folders, and when he needs a pay stub from October, he opens
`2026-10-..._documents/` and finds it immediately.

He pairs this with the rename script (`scripts/rename_files.md`) so the files
inside each folder have useful names like `paystub_001.pdf` instead of
`download.pdf`.

## Real example: a teacher's handouts

A high school teacher downloads lesson plan templates, permission slip PDFs, and
class photos every week. After organizing:

```
2026-11-30_documents/
  lesson_plan_nov.pdf
  permission_slip.pdf
2026-11-30_images/
  classroom_setup.jpg
  student_project.png
```

Come parent-teacher conference time, the teacher opens the November documents
folder and prints the permission slips in seconds.

## Step-by-step: your first organize run

### Step 1: Back up

Copy your Downloads folder to another location before organizing:

```bash
cp -r ~/Downloads ~/Downloads-backup-$(date +%F)
```

On Windows, copy the folder in File Explorer and paste it somewhere safe.

### Step 2: Preview

```bash
python3 /path/to/desktop-automation-guide/scripts/organize_downloads.py \
    ~/Downloads --dry-run
```

Read the preview. Do the categories look right? Are files going where you expect?

### Step 3: Run for real

```bash
python3 /path/to/desktop-automation-guide/scripts/organize_downloads.py \
    ~/Downloads
```

Confirm with `y`.

### Step 4: Check the results

Open your Downloads folder. You should see dated folders like
`2026-12-18_images/` and `2026-12-18_documents/`. Open one and confirm your
files are inside.

### Step 5: Make it a habit

Put a repeating reminder on your calendar: first Saturday of the month,
organize Downloads. It takes thirty seconds once you know the command.

## What the script does not do

To keep this tool safe and simple, it intentionally does not:

* **Delete files.** It only moves them into subfolders.
* **Rename files.** It keeps the original file name. Use the rename script
  (`scripts/rename_files.py`) if you also want better names.
* **Process subfolders.** It only looks at files directly in the folder you
  specify, not inside folders inside that folder.
* **Require the internet.** It runs entirely offline.

## Combining organize and rename

The two scripts work well together. A typical workflow:

1. `organize_downloads.py` -- move files into dated category folders.
2. `rename_files.py` -- inside each folder, give files consistent names.

For example, after organizing:

```bash
python3 scripts/rename_files.py ~/Downloads/2026-12-18_images --pattern "*.jpg" \
    --replacement "photo_{n}.jpg"
```

Now your images are both sorted and named consistently.

## Troubleshooting

**No files were moved.**
The folder may be empty, or all files may already be in dated folders. Check
with `ls ~/Downloads`.

**A folder already exists with today's date.**
That is fine. The script adds files to the existing dated folder, and avoids
name collisions with `_1`, `_2`, and so on.

**Permission denied on macOS.**
macOS protects the Downloads folder. If you get a permission error, grant your
terminal or IDE access to the folder in System Settings > Privacy & Security >
Files and Folders.

**I moved files I did not mean to.**
All files are still in the dated folders -- nothing is deleted. Move them back
to Downloads if needed, or restore from the backup you made in Step 1.

**Python not found.**
On Windows try `python` instead of `python3`. Install Python 3 from python.org
if needed, and check "Add Python to PATH" during installation.

**Files with no extension.**
Files without extensions (for example, a file named `README` with no dot) go
into the `other` category folder.

## Where to go next

* **[Renaming files](renaming-files.md)** gives files consistent names after they
  are organized.
* **[Getting started](getting-started.md)** covers installation and safety habits.
* **[Filling forms](filling-forms.md)** shows how to fill out a local HTML form
  without sending anything to the internet.
* Print the **[starter checklist](checklist.md)** and keep it by your computer.

## Remember

* Always `--dry-run` first.
* Back up your Downloads folder before the first run.
* Files are moved, never deleted or overwritten.
* Everything stays on your computer. Nothing goes to the cloud.

This guide is published by Asdale Dynamics, LLC, an Indiana company making
beginner-friendly tools and education. Start small, stay safe, and enjoy a
Downloads folder you can actually use.

## Appendix A: organize walkthroughs for common situations

### Situation 1: a messy Downloads folder

Your Downloads folder has 120 files: photos, PDFs, installers, zip archives.
You run:

```bash
python3 scripts/organize_downloads.py ~/Downloads --dry-run
```

The preview shows folders like `2026-12-18_images/`, `2026-12-18_documents/`,
`2026-12-18_archives/`, `2026-12-18_installers/`. You confirm, and your
Downloads folder is tidy in seconds.

### Situation 2: monthly pay stubs and shift schedules

You download two pay stubs and three shift PDFs this month. After organizing:

```
2026-12-18_documents/
  paystub_01.pdf
  paystub_02.pdf
  shift_schedule_dec.pdf
  shift_schedule_jan.pdf
```

You can then run the rename script inside that folder to give them consistent
names.

### Situation 3: project files for a side business

You sell crafts online. Downloads contain order forms, shipping labels, and
product photos. After organizing, the documents go to one dated folder and the
photos to another, so you can find shipping labels quickly when orders come in.

## Appendix B: FAQ for organizing

**Q: Will this delete old files?**
A: No. It only moves files into dated subfolders. Nothing is deleted.

**Q: Can I organize a different folder, like Documents?**
A: Yes. Point the script at any folder:
`python3 scripts/organize_downloads.py ~/Documents --dry-run`

**Q: What about files inside folders inside Downloads?**
A: The script only looks at files directly in the folder you name. It does not
go into subfolders.

**Q: Can I choose my own folder names?**
A: Not without editing the script. The dated category naming is fixed by design
to keep things predictable.

**Q: What if I organize the same folder twice in one day?**
A: Both runs use the same date folder. New files join the existing dated folder,
and name collisions get `_1`, `_2`, and so on.

**Q: Where did my files go?**
A: They are in dated folders inside the folder you organized. Open
`~/Downloads` and look for `2026-12-18_images/`, etc.

## Appendix C: monthly organize routine

Put this on your calendar as a repeating reminder:

**First Saturday of every month: Organize Downloads**

1. Back up: `cp -r ~/Downloads ~/Downloads-backup-$(date +%F)`
2. Preview: `python3 scripts/organize_downloads.py ~/Downloads --dry-run`
3. Run: `python3 scripts/organize_downloads.py ~/Downloads --yes`
4. Check: open a dated folder and confirm your files are there.

That is the whole routine. Two minutes, once a month.

## Appendix D: safety reminders specific to organizing

* Always `--dry-run` first.
* Back up your Downloads folder before the first run.
* Files are moved into subfolders, never deleted or overwritten.
* If you move something by mistake, move it back from the dated folder.

This guide is published by Asdale Dynamics, LLC.


## Appendix B: scenario library - real organizing situations

### Situation 1: a messy Downloads folder

Your Downloads folder has 120 files: photos, PDFs, installers, zip archives.
You run:

```bash
python3 scripts/organize_downloads.py ~/Downloads --dry-run
```

The preview shows folders like `2026-12-18_images/`, `2026-12-18_documents/`,
`2026-12-18_archives/`, `2026-12-18_installers/`. You confirm, and your
Downloads folder is tidy in seconds.

### Situation 2: monthly pay stubs and shift schedules

You download two pay stubs and three shift PDFs this month. After organizing:

```
2026-12-18_documents/
  paystub_01.pdf
  paystub_02.pdf
  shift_schedule_dec.pdf
  shift_schedule_jan.pdf
```

You can then run the rename script inside that folder to give them consistent
names.

### Situation 3: project files for a side business

You sell crafts online. Downloads contain order forms, shipping labels, and
product photos. After organizing, the documents go to one dated folder and the
photos to another, so you can find shipping labels quickly when orders come in.

## Appendix C: monthly organize routine

Put this on your calendar as a repeating reminder:

**First Saturday of every month: Organize Downloads**

1. Back up: `cp -r ~/Downloads ~/Downloads-backup-$(date +%F)`
2. Preview: `python3 scripts/organize_downloads.py ~/Downloads --dry-run`
3. Run: `python3 scripts/organize_downloads.py ~/Downloads --yes`
4. Check: open a dated folder and confirm your files are there.

That is the whole routine. Two minutes, once a month.

## Appendix D: troubleshooting deep dive

### No files were moved

The folder may be empty, or all files may already be in dated folders. Check:

```bash
ls ~/Downloads
```

### Permission denied on macOS

macOS protects the Downloads folder. Grant your terminal access in System
Settings > Privacy & Security > Files and Folders.

### I moved files I did not mean to

All files are still in the dated folders -- nothing is deleted. Move them back
to Downloads if needed, or restore from the backup you made.

### Files with no extension

Files without extensions (for example, a file named `README` with no dot) go
into the `other` category folder.

## Appendix E: quick reference card

| Task | Command |
|------|---------|
| Preview organize | `--dry-run` |
| Run for real | omit `--dry-run` |
| Skip confirmation | `--yes` |
| Extra detail | `-v` |
| Folder to organize | first argument, e.g. `~/Downloads` |

Back up first. Dry-run always. Files are moved, never deleted.

This guide is published by Asdale Dynamics, LLC.


## Appendix F: combining organize with rename - a complete workflow

Here is a full end-to-end example of using both scripts together.

**Monday:** Your Downloads folder has twenty files from the week: photos of a
receipt, a PDF invoice, a zip of product images, and an installer. You run:

```bash
python3 scripts/organize_downloads.py ~/Downloads --dry-run
```

The preview shows files moving into `2026-12-21_documents/`,
`2026-12-21_images/`, `2026-12-21_archives/`, and `2026-12-21_installers/`. You
confirm.

**Tuesday:** Inside `2026-12-21_documents/`, the invoice PDF is named
`invoice.pdf`. You rename it:

```bash
python3 scripts/rename_files.py ~/Downloads/2026-12-21_documents --pattern "*.pdf" \
    --replacement "invoice_{n}.pdf" --dry-run
```

You confirm, and it becomes `invoice_001.pdf`.

**Wednesday:** Inside `2026-12-21_images/`, you rename the product photos:

```bash
python3 scripts/rename_files.py ~/Downloads/2026-12-21_images --pattern "*.jpg" \
    --replacement "product_{n}.jpg" --dry-run
```

Now every file has a useful name and a sensible location.

## Appendix G: why dated folders work

Dated folders solve two problems at once. First, they group files by when you
downloaded them, which matches how you remember things: "I downloaded that last
month." Second, they keep the Downloads folder itself short. Instead of one
folder with a thousand files, you have a dozen folders with a few dozen files
each. Each folder is quick to scan.

## Appendix H: keeping Downloads clean between organises

Between your monthly organize runs, a few habits keep Downloads from growing
wild:

* Download files directly into project folders when your browser lets you choose
  a location.
* Delete obvious junk (old installers you already ran) right after downloading.
* Move important files out of Downloads the same day you download them.

These small habits mean your monthly organize has less work to do.

## Appendix I: quick reference card (expanded)

| Task | Command |
|------|---------|
| Preview organize | `--dry-run` |
| Run for real | omit `--dry-run` |
| Skip confirmation | `--yes` |
| Extra detail | `-v` |
| Folder to organize | first argument, e.g. `~/Downloads` |
| Back up first | `cp -r ~/Downloads ~/Downloads-backup-$(date +%F)` |
| Combine with rename | run rename inside each dated folder |

Back up first. Dry-run always. Files are moved, never deleted.

This guide is published by Asdale Dynamics, LLC.


## Appendix J: what a tidy Downloads looks like

After a few months of monthly organizing, your Downloads folder looks like this:

```
Downloads/
  2026-10-05_archives/
  2026-10-05_documents/
  2026-10-05_images/
  2026-11-02_archives/
  2026-11-02_documents/
  2026-11-02_images/
  2026-11-02_video/
  2026-12-07_documents/
  2026-12-07_images/
  2026-12-07_other/
  Downloads-backup-2026-12-07/
```

Each dated folder holds a small, manageable set of files. When you need a file
from November, you open the November folders and look in documents or images.
You never scroll through a thousand mixed files again.

## Appendix K: final quick reference

| Task | Command |
|------|---------|
| Preview | `--dry-run` |
| Run for real | omit `--dry-run` |
| Skip confirmation | `--yes` |
| Extra detail | `-v` |
| Back up Downloads | `cp -r ~/Downloads ~/Downloads-backup-$(date +%F)` |

Back up first. Dry-run always. Files are moved, never deleted or overwritten.

This guide is published by Asdale Dynamics, LLC.


## Appendix L: FAQ continued

**Q: Can I organize the Desktop folder too?**
A: Yes. Point the script at any folder:
`python3 scripts/organize_downloads.py ~/Desktop --dry-run`

**Q: Do dated folders pile up forever?**
A: Only as long as you keep them. You can delete old dated folders you no
longer need, or move them to an archive drive.

**Q: Can I change the date format?**
A: Not without editing the script. The `YYYY-MM-DD` format is used because it
sorts correctly by name.

**Q: Is there a mobile version?**
A: No. These scripts run on desktop computers with Python installed.

Back up first. Dry-run always. Files are moved, never deleted or overwritten.

This guide is published by Asdale Dynamics, LLC.


## Final note

Start with one folder, run one dry run, and back up first. A tidy Downloads
folder is built one Saturday at a time, and the time you save adds up.

This guide is published by Asdale Dynamics, LLC.


Keep the starter checklist by your desk and check items off as you go. This
guide is published by Asdale Dynamics, LLC.

