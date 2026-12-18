# Filling Forms Safely on Your Computer

Filling out forms is one of those small chores that repeats all the time:
newsletters, event sign-ups, account registrations, feedback surveys, library
cards, reward programs. Each one asks for your name, email, address, and the
same few details over and over. Typing them by hand every time is slow, and
typos creep in -- especially when you are tired or in a hurry.

This guide shows you how to practice filling out forms locally on your computer,
using a free script from Asdale Dynamics, LLC. The script takes a local HTML
form and a data file you control, and produces a filled-in copy of the form you
can open in your browser. Nothing is submitted. Nothing goes to the internet.
No browser automation is required.

## Why practice form filling locally

Most form-filling tools either cost money, require a browser extension, or send
your data to a cloud service. Those tools work, but they are not always
beginner-friendly, and they are not always private.

Practicing locally gives you three advantages:

1. **Privacy.** Your data never leaves your computer.
2. **Safety.** You cannot accidentally submit a form to the wrong website.
3. **Learning.** You see exactly how form fields line up with data, which helps
   when you do fill out real forms online.

The script in this guide is a learning tool and a template. It fills a practice
form you control, so there is no risk of sending personal information anywhere
by mistake.

## Meet the fill form script

The script is `scripts/fill_form.py`. Here is what it does:

* Reads an HTML form file you provide.
* Reads a JSON data file you provide, mapping field names to values.
* Fills in inputs, text areas, and drop-down selections that match the field names.
* Writes a new HTML file with the values filled in.
* Never touches the original form file.
* Never submits anything to the internet.

### What you need

Two files:

1. **A form file** (for example, `practice_form.html`) -- an HTML file with a
   form.
2. **A data file** (for example, `practice_form.json`) -- a JSON file with your
   values.

We provide both in `scripts/templates/` so you can try it immediately.

### Basic usage

```bash
python3 scripts/fill_form.py scripts/templates/practice_form.json \
    scripts/templates/practice_form.html output/filled_form.html
```

The arguments are: data file first, form file second, output file third.

If the output file already exists, the script writes to a numbered variant
(`filled_form_1.html`) so nothing is overwritten.

### Example data file

Here is `scripts/templates/practice_form.json`:

```json
{
  "first_name": "Dylan",
  "last_name": "Asdale",
  "email": "dylan@example.com",
  "phone": "555-0100",
  "address": "123 Main Street\nIndianapolis, IN 46202",
  "newsletter": "yes",
  "comments": "Practice submission from the Asdale Dynamics desktop automation guide."
}
```

Each key matches a form field name. The values are what will appear in the form.

### Example form file

Here is `scripts/templates/practice_form.html`:

```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Practice form</title>
</head>
<body>
<form action="#" method="post">
  <p>First name: <input type="text" name="first_name" value=""></p>
  <p>Last name: <input type="text" name="last_name" value=""></p>
  <p>Email: <input type="email" name="email" value=""></p>
  <p>Phone: <input type="tel" name="phone" value=""></p>
  <p>Address: <textarea name="address"></textarea></p>
  <p>Newsletter:
    <select name="newsletter">
      <option value="no">No thanks</option>
      <option value="yes">Yes, sign me up</option>
    </select>
  </p>
  <p>Comments: <textarea name="comments"></textarea></p>
</form>
</body>
</html>
```

### Running the script

```bash
python3 scripts/fill_form.py scripts/templates/practice_form.json \
    scripts/templates/practice_form.html /tmp/filled_form.html
```

The script writes `/tmp/filled_form.html`. Open it in your browser:

```bash
# Mac
open /tmp/filled_form.html

# Linux
xdg-open /tmp/filled_form.html

# Windows
start /tmp/filled_form.html
```

You will see the form with Dylan's information filled in. The newsletter
drop-down shows "Yes, sign me up" because the data said `"newsletter": "yes"`.

## What gets filled

The script handles three kinds of form fields:

### Text inputs

```html
<input type="text" name="first_name" value="">
```

Becomes:

```html
<input type="text" name="first_name" value="Dylan">
```

### Text areas

```html
<textarea name="address"></textarea>
```

Becomes:

```html
<textarea name="address">123 Main Street
Indianapolis, IN 46202</textarea>
```

### Drop-down selections

```html
<select name="newsletter">
  <option value="no">No thanks</option>
  <option value="yes">Yes, sign me up</option>
</select>
```

With `"newsletter": "yes"`, becomes:

```html
<select name="newsletter">
  <option value="no">No thanks</option>
  <option value="yes" selected>Yes, sign me up</option>
</select>
```

The matching option gets the `selected` attribute, so your browser shows it as
the chosen answer.

## Making your own form and data

You can use this script with any HTML form and any data file. Here is how.

### Step 1: Save a form as HTML

Find a form you fill out regularly. In your browser, right-click the page and
choose "Save As" to save it as HTML. Open the saved file in a text editor and
look for `name="..."` attributes on inputs, text areas, and selects. Those names
are the keys your JSON data file needs.

If the saved form submits to a website, that is fine -- this script only reads
the file locally. It never clicks submit.

### Step 2: Create a JSON data file

Make a file like `my_data.json`:

```json
{
  "first_name": "Your Name",
  "email": "you@example.com",
  "phone": "555-0000",
  "address": "Your street address",
  "comments": "Your message here"
}
```

The keys must match the `name` attributes in the form exactly, including
capitalization and underscores. `first_name` does not match `FirstName`.

### Step 3: Run the script

```bash
python3 scripts/fill_form.py my_data.json saved_form.html filled_form.html
```

Open `filled_form.html` in your browser to review the filled form.

### Step 4: Print or save (optional)

Print the filled form to PDF from your browser, or save it for your records.
Since it is just an HTML file on your computer, you control where it goes.

## A real-world pattern: the repeated form

Dylan Asdale, founder of Asdale Dynamics, LLC, signs up for author events,
library talks, and newsletter lists as part of promoting his book *The Massive
AI Manual*. Each form asks for the same details: name, email, book title,
website.

Instead of typing them each time, he keeps a `author_data.json` file:

```json
{
  "first_name": "Dylan",
  "last_name": "Asdale",
  "email": "dylan@example.com",
  "organization": "Asdale Dynamics, LLC",
  "book_title": "The Massive AI Manual",
  "website": "https://dylanasdale.github.io",
  "bio": "Registered nurse turned AI author and founder of Asdale Dynamics, LLC."
}
```

He fills practice forms locally to double-check spelling before typing into the
real form online. The local file is his scratchpad, never submitted.

### Adapting this pattern for yourself

Pick the five to ten pieces of information you type most often:

* Full name
* Email address
* Phone number
* Street address
* City, state, ZIP
* Employer or organization name
* Website or portfolio link

Put them in a JSON file and keep it in a folder you can find quickly. When a
form comes up, open your practice form, fill it locally, check it, and then type
into the real website.

## Safety and privacy rules

This script is designed to be safe, but safety depends on how you use it:

1. **Never put real passwords or secrets in the JSON file.** This tool is for
   names, addresses, and similar non-secret information.
2. **Never open the filled HTML on a public computer without deleting it
   afterward.** The file contains your information.
3. **Never submit the filled form unless you mean to.** The script produces a
   file; it does not click buttons or send data.
4. **Keep your JSON file backed up.** It contains information you do not want
   to retype.

Nothing in this guide sends data to Asdale Dynamics, LLC, to the cloud, or to
any server. All processing happens on your computer.

## Troubleshooting

**A field was not filled.**
Check that the key in your JSON exactly matches the `name` attribute in the
HTML, including capitalization. `first_name` does not match `FirstName`.

**The output file was not created.**
Check that the folder for the output exists, or that you gave a writable path
like `/tmp/filled_form.html`.

**Special characters look wrong.**
The script escapes HTML characters automatically, so `<`, `>`, and `&` in your
data are displayed safely, not treated as HTML tags.

**Nothing happened.**
Make sure you passed the arguments in the right order: data file first, form
file second, output file third.

**The drop-down did not select my choice.**
Make sure the value in your JSON exactly matches a `value=` attribute on one of
the `<option>` tags. The comparison is exact, including capitalization.

## Where to go next

* **[Renaming files](renaming-files.md)** gives your downloads consistent names.
* **[Organizing downloads](organizing-downloads.md)** moves files into dated
  folders.
* **[Getting started](getting-started.md)** covers installation and safety habits.
* Print the **[starter checklist](checklist.md)** and keep it by your computer.

## Remember

* Fill forms locally first, then type into real websites.
* Never put passwords or secrets in the JSON file.
* The script never submits anything to the internet.
* Everything stays on your computer.

This guide is published by Asdale Dynamics, LLC, an Indiana company making
beginner-friendly tools and education. Take it one field at a time.

## Appendix A: form filling walkthroughs for common situations

### Situation 1: newsletter sign-up

A website asks for your name and email. Your `newsletter.json`:

```json
{
  "first_name": "Dylan",
  "last_name": "Asdale",
  "email": "dylan@example.com"
}
```

You save the newsletter page as HTML, run the script, open the filled file in
your browser, and check that your name and email appear correctly. Then you type
into the real website.

### Situation 2: event registration

A library event form asks for name, email, phone, and a comment. Your
`event.json`:

```json
{
  "first_name": "Dylan",
  "last_name": "Asdale",
  "email": "dylan@example.com",
  "phone": "555-0100",
  "comments": "I plan to attend the AI basics workshop on Saturday."
}
```

Fill locally, review, then submit online.

### Situation 3: author event forms

Dylan Asdale, founder of Asdale Dynamics, LLC, promotes his book *The Massive
AI Manual* at library events and bookstores. Each form asks for the same
details. His `author_events.json`:

```json
{
  "first_name": "Dylan",
  "last_name": "Asdale",
  "email": "dylan@example.com",
  "organization": "Asdale Dynamics, LLC",
  "book_title": "The Massive AI Manual",
  "website": "https://dylanasdale.github.io",
  "phone": "555-0100",
  "address": "123 Main Street\nIndianapolis, IN 46202",
  "comments": "Author visit request for The Massive AI Manual."
}
```

He fills a practice form locally to check spelling, then types into the real
form. The JSON file is his reusable scratchpad.

## Appendix B: building your personal data file

Pick five to ten details you type most often:

1. Full name
2. Email address
3. Phone number
4. Street address
5. City, state, ZIP
6. Employer or organization
7. Website or portfolio link
8. A short bio sentence

Save them in `my_info.json`:

```json
{
  "first_name": "Your Name",
  "last_name": "Your Last Name",
  "email": "you@example.com",
  "phone": "555-0000",
  "address": "Your street address\nYour city, ST ZIP",
  "organization": "Your employer or LLC",
  "website": "https://your-site.example.com",
  "bio": "A sentence or two about you."
}
```

Keep this file backed up. It saves you retyping the same facts for months.

## Appendix C: FAQ for form filling

**Q: Can I submit the form automatically?**
A: No. This script creates a filled HTML file on your computer. It does not
click buttons or send data anywhere.

**Q: Can I use this on any website form?**
A: You can save a website's form as HTML and fill it locally for practice, but
you still type into the real website yourself. The script is a rehearsal tool.

**Q: Do the JSON keys have to match exactly?**
A: Yes. The key must match the form field's `name` attribute exactly,
including capitalization and underscores.

**Q: What if a form has fields the script does not recognize?**
A: The script only fills inputs, text areas, and select drop-downs. Checkboxes
and radio buttons are not filled by this version.

**Q: Is my data safe?**
A: Yes. Everything happens on your computer. Nothing is uploaded, and nothing
is sent to Asdale Dynamics, LLC or any other server.

**Q: Can I store passwords in the JSON file?**
A: No. Never put passwords, credit card numbers, or social security numbers in
the JSON file. This tool is for non-secret information like names and addresses.

## Appendix D: safety reminders specific to form filling

* Never put passwords or secrets in the JSON file.
* Review the filled HTML in your browser before printing or saving.
* The script never submits anything to the internet.
* Delete filled forms from public computers after use.

This guide is published by Asdale Dynamics, LLC.


## Appendix B: scenario library - real form filling situations

### Situation 1: newsletter sign-up

A website asks for your name and email. Your `newsletter.json`:

```json
{
  "first_name": "Dylan",
  "last_name": "Asdale",
  "email": "dylan@example.com"
}
```

You save the newsletter page as HTML, run the script, open the filled file in
your browser, and check that your name and email appear correctly. Then you type
into the real website.

### Situation 2: event registration

A library event form asks for name, email, phone, and a comment. Your
`event.json`:

```json
{
  "first_name": "Dylan",
  "last_name": "Asdale",
  "email": "dylan@example.com",
  "phone": "555-0100",
  "comments": "I plan to attend the AI basics workshop on Saturday."
}
```

Fill locally, review, then submit online.

### Situation 3: author event forms

Dylan Asdale, founder of Asdale Dynamics, LLC, promotes his book *The Massive
AI Manual* at library events and bookstores. Each form asks for the same
details. His `author_events.json`:

```json
{
  "first_name": "Dylan",
  "last_name": "Asdale",
  "email": "dylan@example.com",
  "organization": "Asdale Dynamics, LLC",
  "book_title": "The Massive AI Manual",
  "website": "https://dylanasdale.github.io",
  "phone": "555-0100",
  "address": "123 Main Street\nIndianapolis, IN 46202",
  "comments": "Author visit request for The Massive AI Manual."
}
```

He fills a practice form locally to check spelling, then types into the real
form. The JSON file is his reusable scratchpad.

## Appendix C: building your personal data file

Pick five to ten details you type most often:

1. Full name
2. Email address
3. Phone number
4. Street address
5. City, state, ZIP
6. Employer or organization
7. Website or portfolio link
8. A short bio sentence

Save them in `my_info.json`:

```json
{
  "first_name": "Your Name",
  "last_name": "Your Last Name",
  "email": "you@example.com",
  "phone": "555-0000",
  "address": "Your street address\nYour city, ST ZIP",
  "organization": "Your employer or LLC",
  "website": "https://your-site.example.com",
  "bio": "A sentence or two about you."
}
```

Keep this file backed up. It saves you retyping the same facts for months.

## Appendix D: troubleshooting deep dive

### A field was not filled

Check that the key in your JSON exactly matches the `name` attribute in the
HTML, including capitalization. `first_name` does not match `FirstName`.

### The output file was not created

Check that the folder for the output exists, or that you gave a writable path
like `/tmp/filled_form.html`.

### Special characters look wrong

The script escapes HTML characters automatically, so `<`, `>`, and `&` in your
data are displayed safely, not treated as HTML tags.

### Nothing happened

Make sure you passed the arguments in the right order: data file first, form
file second, output file third.

### The drop-down did not select my choice

Make sure the value in your JSON exactly matches a `value=` attribute on one of
the `<option>` tags. The comparison is exact, including capitalization.

### The form has checkboxes or radio buttons

This version of the script fills inputs, text areas, and select drop-downs.
Checkboxes and radio buttons are not filled automatically. Fill those by hand
in your browser after opening the output file.

## Appendix E: quick reference card

| Task | Command |
|------|---------|
| Fill a form | `python3 scripts/fill_form.py data.json form.html out.html` |
| Argument order | data, form, output |
| Collision safety | output gets `_1`, `_2`, ... if it exists |
| Browser preview | `open out.html` (Mac) / `xdg-open out.html` (Linux) |

Never put passwords in the JSON file. Nothing is submitted to the internet.

This guide is published by Asdale Dynamics, LLC.


## Appendix C: combining form filling with your routine

Form filling works best as part of a weekly routine. Here is one example:

**Monday:** A conference sends you a speaker form. You save the page as HTML,
create `speaker.json` with your details, and run:

```bash
python3 scripts/fill_form.py speaker.json speaker_form.html filled_speaker.html
```

You open `filled_speaker.html` in your browser, check the spelling of your book
title and website, then type into the real form.

**Thursday:** A newsletter sign-up asks for your name and email. You reuse
`my_info.json`, fill a local copy, verify, and type online.

**Friday:** You review the `output/` folder where you saved filled forms, print
anything you need for your records, and delete the rest.

Ten minutes a week, and you never type the same address twice from memory.

## Appendix D: JSON format reminders

JSON is picky about formatting. Keep these rules in mind:

* Keys and string values are in double quotes: `"email": "you@example.com"`.
* Pairs are separated by commas, but not after the last pair.
* Use `\n` inside a string for a new line: `"address": "Line 1\nLine 2"`.
* No comments allowed in JSON. If you want notes, keep them in a separate file.

If your JSON has a syntax error, the script will report it and stop before
writing anything. Fix the error and run again.

## Appendix E: troubleshooting deep dive

### A field was not filled

Check that the key in your JSON exactly matches the `name` attribute in the
HTML, including capitalization. `first_name` does not match `FirstName`.

### The output file was not created

Check that the folder for the output exists, or that you gave a writable path
like `/tmp/filled_form.html`.

### Special characters look wrong

The script escapes HTML characters automatically, so `<`, `>`, and `&` in your
data are displayed safely, not treated as HTML tags.

### Nothing happened

Make sure you passed the arguments in the right order: data file first, form
file second, output file third.

### The drop-down did not select my choice

Make sure the value in your JSON exactly matches a `value=` attribute on one of
the `<option>` tags. The comparison is exact, including capitalization.

### The form has checkboxes or radio buttons

This version of the script fills inputs, text areas, and select drop-downs.
Checkboxes and radio buttons are not filled automatically. Fill those by hand
in your browser after opening the output file.

## Appendix F: quick reference card

| Task | Command |
|------|---------|
| Fill a form | `python3 scripts/fill_form.py data.json form.html out.html` |
| Argument order | data, form, output |
| Collision safety | output gets `_1`, `_2`, ... if it exists |
| Browser preview | `open out.html` (Mac) / `xdg-open out.html` (Linux) |

Never put passwords in the JSON file. Nothing is submitted to the internet.

This guide is published by Asdale Dynamics, LLC.

