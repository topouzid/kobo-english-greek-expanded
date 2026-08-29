# Install the English → Greek Dictionary on Kobo

This folder contains the ready-to-use compiled **English → Greek dictionary for Kobo eReaders**, based on the **2026 WikDict English → Greek dictionary** merged with **Greek Wiktionary data extracted on 2026-08-28 by [Kaikki.org](https://kaikki.org/)**.

The merged dictionary contains **78,830 unique English headwords across 103,023 dictionary entries**.

## Installation

Connect your Kobo to your computer by USB.

On current Kobo firmware, custom dictionaries can be placed in:

```text
KOBOeReader/.kobo/custom-dict/
```

Create the `custom-dict` directory if it does not already exist.

Copy the supplied dictionary ZIP into it:

```text
KOBOeReader
└── .kobo
    └── custom-dict
        └── dicthtml-en-el.zip
```

**Do not unzip the dictionary file.**

Safely eject the Kobo and disconnect the USB cable.

If the dictionary does not appear immediately, restart the Kobo.

## Using the Dictionary

Open any English-language book and long-press an English word.

In the dictionary popup, select:

**English - Ελληνικά (custom)**

The dictionary should display Greek definitions from **WikDict**, the **Greek Wiktionary**, or both when entries from both sources are available.

Because the two dictionaries were merged rather than one replacing the other, some words may have multiple definitions or grammatical entries.

## Greek Fonts on Kobo

The Kobo Clara BW does not officially support Greek as a system language. Depending on your firmware and system fonts, Greek characters in dictionary definitions or other parts of the Kobo interface may therefore appear incorrectly.

If this happens, see:

**[IreneGR - Kobo UI Greek Fonts Support](https://github.com/irenegr/kobo-ui-greek-fonts-support)**

This project adds Greek font support to Kobo system elements, including dictionary definitions, book titles, collections and other UI text.

Follow the installation instructions provided in IreneGR's repository.

The Greek-font modification is separate from this dictionary and is **not required** if Greek characters already display correctly on your Kobo.

## Notes

This dictionary is installed only as a custom dictionary under:

```text
.kobo/custom-dict/
```

For information about how this dictionary was built, its sources, licensing and attribution, see the main repository [`README.md`](../README.md).
