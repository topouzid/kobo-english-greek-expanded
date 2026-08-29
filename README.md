# Expanded English → Greek Dictionary for Kobo

A practical method for building a much larger **English → Greek dictionary for Kobo eReaders** by merging:

1. **WikDict English → Greek** — useful compact bilingual translations, pronunciation data, parts of speech, and inflected-word lookup where available.
2. **English entries from the Greek Wiktionary**, extracted and structured by **Kaikki.org / Wiktextract** — many additional English headwords and Greek-language definitions which fill gaps in WikDict.

The result is a single Kobo `dicthtml` dictionary which keeps the strengths of both sources.

This was tested successfully on a **Kobo Clara BW**.

> **Important:** I do not claim ownership of the dictionary content.  
> The lexical data comes from WikDict, Wiktionary, Kaikki.org/Wiktextract, and their contributors. See **Attribution and licensing** below.

---

## Why make this?

Kobo does not currently provide an official English → Greek translation dictionary.

WikDict provides a ready-made Kobo English → Greek dictionary and is very useful, but its coverage is incomplete. During normal reading, for example:

- `posture` was missing.
- `confrontation` was missing.
- `assured` worked well and correctly resolved to the verb `assure`, including pronunciation and the Greek translation `διαβεβαιώνω`.

The Greek-language Wiktionary contains many English entries which WikDict does not expose in its English → Greek dictionary.

For example, it contains Greek definitions for words such as:

- `posture`
- `confrontation`
- `assured`

It also distinguishes different grammatical meanings where Wiktionary contains them.

Rather than replacing WikDict, this project **merges the two sources**.

That way, useful WikDict definitions remain available while Greek-Wiktionary entries provide substantially better coverage.

---

# Sources

## 1. WikDict English → Greek Kobo dictionary

WikDict:

https://www.wikdict.com/

WikDict download page:

https://www.wikdict.com/page/download

Direct Kobo dictionary directory:

https://download.wikdict.com/dictionaries/kobo/

English → Greek Kobo dictionary:

https://download.wikdict.com/dictionaries/kobo/dicthtml-en-el.zip

WikDict states that its dictionary data is extracted from Wiktionary through the DBnary project and is distributed under the Creative Commons Attribution-ShareAlike license.

---

## 2. Greek Wiktionary English entries via Kaikki.org

Kaikki.org:

https://kaikki.org/

Greek-Wiktionary machine-readable dictionaries:

https://kaikki.org/elwiktionary/

English entries in the Greek Wiktionary:

https://kaikki.org/elwiktionary/English/index.html

The convenient postprocessed English-only JSONL file used when this dictionary was built:

https://kaikki.org/elwiktionary/English/kaikki.org-dictionary-English.jsonl

At the time of writing this file is approximately 35–36 MB (fetched on August 30th, 2026).

Kaikki currently labels these per-language postprocessed JSONL downloads as **deprecated**, so they may eventually disappear. If that happens, use Kaikki's current raw-data download instead:

https://kaikki.org/elwiktionary/rawdata.html

The Greek-Wiktionary dataset contains English entries whose glosses and dictionary information are written in Greek.

Kaikki generates this machine-readable data using **Wiktextract**:

https://github.com/tatuylonen/wiktextract

---

## 3. Kobo dictionary tools: dictutil / dictgen

Patrick Gaskin's `dictutil` project:

https://github.com/pgaskin/dictutil

Documentation:

https://pgaskin.net/dictutil/

Releases:

https://github.com/pgaskin/dictutil/releases

This project uses:

- `dictgen`
- `dictzip-decompile`

`dictgen` can compile Kobo dictionaries from `.df` dictionary source files and can merge multiple `.df` files into one dictionary. Duplicate entries are supported and are displayed sequentially.

`dictzip-decompile` converts an existing Kobo `dicthtml*.zip` dictionary back into a `.df` source file.

The build documented here used **dictutil v0.3.2**. Use the correct version for your machine - linux, windows, darwin (macos), 32/64 bit.

---

# Files used

Place these files in one working directory:

```text
dicthtml-en-el.zip
kaikki.org-dictionary-English.jsonl
kaikki_el_to_kobo_df_v2.py
dictgen
dictzip-decompile
```

Where:

```text
dicthtml-en-el.zip
```

is the original WikDict English → Greek Kobo dictionary.

```text
kaikki.org-dictionary-English.jsonl
```

is the English subset extracted from the Greek Wiktionary by Kaikki.

```text
kaikki_el_to_kobo_df_v2.py
```

is the converter included with this project, created by ChatGPT, edited by me.

---

# macOS preparation

These instructions were performed on macOS.

## Showing hidden files in Finder

The Kobo's `.kobo` directory is hidden.

In Finder press:

```text
Command + Shift + .
```

Pressing the shortcut again hides hidden files.

---

# Download dictgen and dictzip-decompile

From the `dictutil` v0.3.2 release, download the macOS/Darwin binaries:

```text
dictgen-darwin-64bit
dictzip-decompile-darwin-64bit
```

`Darwin` is the platform name used for macOS.

Rename them for convenience:

```bash
mv dictgen-darwin-64bit dictgen
mv dictzip-decompile-darwin-64bit dictzip-decompile
```

Make them executable:

```bash
chmod +x dictgen
chmod +x dictzip-decompile
```

No `sudo` or `sudo su` is required when the files are in a directory owned by your user.

---

# macOS Gatekeeper

Because these downloaded command-line binaries are not notarized Apple applications, macOS may display a message similar to:

> Apple could not verify that this file is free of malware.

Do **not** disable Gatekeeper globally.

If the binaries were downloaded from the official `pgaskin/dictutil` release, remove the quarantine attribute only from these files:

```bash
xattr -d com.apple.quarantine dictgen
xattr -d com.apple.quarantine dictzip-decompile
```

Then confirm that the tools run:

```bash
./dictgen --help
```

and:

```bash
./dictzip-decompile --help
```

The `./` means:

> run this executable from the current directory.

Without `./`, macOS searches the directories contained in `$PATH`.

On Apple Silicon Macs, macOS may use or request Rosetta 2 if the downloaded binary requires Intel compatibility.

---

# Step 1 — Download the original WikDict dictionary

Download:

```text
dicthtml-en-el.zip
```

from:

https://download.wikdict.com/dictionaries/kobo/dicthtml-en-el.zip

Keep this file unchanged.

This dictionary provides useful existing English → Greek definitions which we want to preserve.

---

# Step 2 — Download the Greek-Wiktionary English dataset

Download:

```text
kaikki.org-dictionary-English.jsonl
```

from:

https://kaikki.org/elwiktionary/English/kaikki.org-dictionary-English.jsonl

This contains the English entries extracted from the **Greek-language edition of Wiktionary**.

This distinction matters:

- WikDict is built from Wiktionary/DBnary bilingual translation data.
- This second source consists of English dictionary entries in **Greek Wiktionary**, where the definitions themselves are written in Greek.

The two sources therefore complement each other.

---

# Step 3 — Convert the Kaikki JSONL file into dictgen format

This repository contains:

```text
kaikki_el_to_kobo_df_v2.py
```

Run:

```bash
python3 kaikki_el_to_kobo_df_v2.py \
  kaikki.org-dictionary-English.jsonl \
  greek-wiktionary-en-el.df
```

This creates:

```text
greek-wiktionary-en-el.df
```

The converter:

- reads English entries from the Kaikki JSONL data;
- preserves multiple Greek glosses;
- adds grammatical part-of-speech information;
- adds available word forms as Kobo lookup variants;
- emits the definitions as raw HTML suitable for `dictgen`;
- preserves source attribution under every Kaikki-derived entry:

```text
Ελληνικό Βικιλεξικό · μέσω kaikki.org
```

The attribution is intentionally retained in the final dictionary.

---

## Why the converter writes raw HTML

An earlier version of the converter placed some information into `dictgen` header lines.

This eventually produced an error similar to:

```text
Error: input "greek-wiktionary-en-el.df":
dictfile: line XXXXX: multiple header infos (: or ::)
specified in definition block.
```

The corrected converter avoids this by writing each definition body as raw HTML and placing the part-of-speech information inside the definition itself.

This prevents definition text from accidentally being interpreted as `.df` control syntax.

Use the **v2 converter** included in this repository.

---

# Step 4 — Test-compile the Greek-Wiktionary dictionary

Before merging, it is useful to verify that `dictgen` accepts the generated file:

```bash
./dictgen \
  -o greek-wiktionary-test.zip \
  greek-wiktionary-en-el.df
```

If this succeeds, the generated `.df` is valid.

The test ZIP is not required after this point.

---

# Step 5 — Decompile the existing WikDict Kobo dictionary

Convert the WikDict Kobo ZIP back into `.df` form:

```bash
./dictzip-decompile \
  -o wikdict-en-el.df \
  dicthtml-en-el.zip
```

This creates:

```text
wikdict-en-el.df
```

We now have two dictionary source files:

```text
wikdict-en-el.df
greek-wiktionary-en-el.df
```

---

# Step 6 — Merge both dictionaries

Run:

```bash
./dictgen \
  -o dicthtml-en-el-MERGED.zip \
  wikdict-en-el.df \
  greek-wiktionary-en-el.df
```

`dictgen` supports multiple input `.df` files.

When duplicate headwords exist, both entries may be retained and displayed sequentially rather than one source simply overwriting the other.

This is useful for words such as:

```text
assured
```

where WikDict may provide a concise verb translation and pronunciation while Greek Wiktionary may contain additional grammatical entries or senses.

In the build tested for this project, `dictgen` reported:

```text
Successfully wrote 103027 entries from 2 dictfile(s)
to dictzip dicthtml-en-el-MERGED.zip.
```

The number of entries is **not** the same thing as the number of unique English words. Multiple entries can exist for a single headword.

---

# Step 7 — Optional rename

For convenience, rename:

```text
dicthtml-en-el-MERGED.zip
```

to:

```text
dicthtml-en-el.zip
```

For example:

```bash
mv dicthtml-en-el-MERGED.zip dicthtml-en-el.zip
```

Keep a backup of the original WikDict ZIP so that it is always easy to restore.

---

# Step 8 — Install on Kobo

Connect the Kobo by USB.

On current Kobo firmware, custom dictionaries can be placed in:

```text
KOBOeReader/.kobo/custom-dict/
```

Create the directory if it does not already exist.

Copy the final ZIP into it:

```text
KOBOeReader
└── .kobo
    └── custom-dict
        └── dicthtml-en-el.zip
```

Do **not** unzip the dictionary.

Safely eject the Kobo and disconnect the USB cable.

If necessary, restart the Kobo.

---

# Testing

Open an English EPUB or KEPUB and long-press an English word.

Useful test words from the original build were:

```text
posture
confrontation
assured
```

The original WikDict dictionary did not return definitions for `posture` or `confrontation` in our testing.

The merged dictionary did.

For `assured`, the useful WikDict verb entry remains available while additional Greek-Wiktionary material can coexist with it.

---

# What the merge does — and does not do

This is **not** a new independently authored English → Greek dictionary.

It is a Kobo-compatible compilation of existing open dictionary sources.

It does not use AI-generated translations to fill missing words.

The quality, completeness, grammar, spelling, and wording of individual definitions depend on the upstream dictionary data.

There will still be English words or senses which neither source contains.

The purpose of the merge is simply to make the available open English → Greek data much more useful during normal Kobo reading.

---

# Attribution and licensing

## WikDict

WikDict:

https://www.wikdict.com/

WikDict is created by **Karl Bartel**.

WikDict states that its data is extracted from Wiktionary through the **DBnary** project and is licensed under the **Creative Commons Attribution-ShareAlike (CC BY-SA)** license.

DBnary:

https://kaiko.getalp.org/about-dbnary/

Wiktionary:

https://www.wiktionary.org/

---

## Greek Wiktionary

The Greek-language Wiktionary:

https://el.wiktionary.org/

The dictionary definitions and lexical content ultimately come from Wiktionary contributors.

Kaikki states that its extracted Wiktionary data is made available under the same licenses as Wiktionary:

- Creative Commons Attribution-ShareAlike
- GNU Free Documentation License (GFDL)

Wiktionary copyright information:

https://en.wiktionary.org/wiki/Wiktionary:Copyrights

---

## Kaikki.org and Wiktextract

Kaikki.org:

https://kaikki.org/

The machine-readable Greek-Wiktionary dataset used here is produced using **Wiktextract**, created by **Tatu Ylonen**.

Wiktextract:

https://github.com/tatuylonen/wiktextract

Kaikki's raw-data page:

https://kaikki.org/elwiktionary/rawdata.html

Kaikki asks users of the data in academic research to cite:

> Tatu Ylonen, *Wiktextract: Wiktionary as Machine-Readable Structured Data*, Proceedings of the 13th Conference on Language Resources and Evaluation (LREC), pp. 1317–1325, Marseille, 20–25 June 2022.

The converter intentionally leaves the following attribution visible underneath every definition originating from this dataset:

```text
Ελληνικό Βικιλεξικό · μέσω kaikki.org
```

This was deliberately **not removed** from the final build.

---

## dictutil / dictgen

The Kobo dictionary generation and decompilation tools used by this project are from:

**Patrick Gaskin — dictutil**

https://github.com/pgaskin/dictutil

Documentation:

https://pgaskin.net/dictutil/

Please see that repository for the project's own license and copyright terms.

---

# Redistribution

If you redistribute a compiled dictionary ZIP made using this process, do not present the underlying dictionary content as your own work.

At minimum:

- credit WikDict and Karl Bartel;
- credit Wiktionary and its contributors;
- credit the Greek Wiktionary;
- credit Kaikki.org and Wiktextract/Tatu Ylonen;
- preserve the applicable upstream license requirements;
- retain the visible Kaikki/Wiktionary attribution generated by this converter;
- include links to the original projects and source data.

The merged dictionary contains material from sources with open-content licensing requirements, including ShareAlike obligations. Anyone redistributing the compiled dictionary should review and comply with the applicable upstream licenses.

The build/conversion script is separate from the underlying lexical data. If you publish the script itself, give the script its own explicit software license rather than implying that ownership of the dictionary content transfers with it.

This section is intended as provenance and attribution guidance, not legal advice.


---

# Rebuilding later

Both WikDict and Kaikki/Wiktionary can change over time.

To rebuild with newer source data:

1. Download the latest WikDict `dicthtml-en-el.zip`.
2. Download the latest Greek-Wiktionary English JSONL dataset from Kaikki.
3. Run the converter again.
4. Decompile the new WikDict ZIP.
5. Merge the two `.df` files with `dictgen`.
6. Replace the custom dictionary on the Kobo.

Because the Kaikki postprocessed per-language JSONL download is currently marked deprecated, future builds may need a small update to the extraction workflow if Kaikki removes that convenience file.

---

# Credits

This project exists thanks to:

- **Wiktionary contributors** — the underlying collaborative dictionary content.
- **Greek Wiktionary contributors** — Greek definitions of English vocabulary.
- **Karl Bartel / WikDict** — freely available bilingual dictionary data and Kobo builds.
- **DBnary** — structured extraction used by WikDict.
- **Tatu Ylonen / Wiktextract** — structured Wiktionary extraction.
- **Kaikki.org** — downloadable machine-readable Wiktionary datasets.
- **Patrick Gaskin / dictutil** — Kobo dictionary format tooling, `dictgen`, and `dictzip-decompile`.

The goal of this repository is only to make those excellent open resources work together conveniently on Kobo eReaders.

