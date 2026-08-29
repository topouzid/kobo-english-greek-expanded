#!/usr/bin/env python3
"""
Convert the English entries from the Greek Wiktionary/kaikki.org JSONL export
into pgaskin/dictutil "dictgen" .df format for Kobo.

This version writes each definition body as a SINGLE raw-HTML line. That is
intentional: dictgen uses lines beginning with @, &, :, and :: as dictfile
control/header syntax. Raw HTML prevents dictionary text from accidentally
being parsed as a second header.

Input:
  https://kaikki.org/elwiktionary/English/kaikki.org-dictionary-English.jsonl

Usage:
  python3 kaikki_el_to_kobo_df_v2.py \
      kaikki.org-dictionary-English.jsonl \
      greek-wiktionary-en-el.df

Compile:
  ./dictgen -o dicthtml-en-el-greekwiktionary.zip greek-wiktionary-en-el.df

Merge with an existing decompiled Kobo dictionary:
  ./dictgen -o dicthtml-en-el-MERGED.zip \
      wikdict-en-el.df greek-wiktionary-en-el.df
"""

import argparse
import gzip
import html
import json
import re
from pathlib import Path

POS_NAMES = {
    "adj": "επίθετο",
    "adv": "επίρρημα",
    "noun": "ουσιαστικό",
    "verb": "ρήμα",
    "name": "κύριο όνομα",
    "proper_noun": "κύριο όνομα",
    "pron": "αντωνυμία",
    "prep": "πρόθεση",
    "conj": "σύνδεσμος",
    "det": "προσδιοριστής",
    "intj": "επιφώνημα",
    "num": "αριθμητικό",
    "phrase": "φράση",
    "particle": "μόριο",
    "abbrev": "συντομογραφία",
    "article": "άρθρο",
    "suffix": "επίθημα",
    "prefix": "πρόθημα",
}


def open_text(path: Path):
    if path.suffix.lower() == ".gz":
        return gzip.open(path, "rt", encoding="utf-8")
    return path.open("r", encoding="utf-8")


def one_line(value):
    if value is None:
        return ""
    return re.sub(r"\s+", " ", str(value)).strip()


def safe_header(value):
    """Keep a headword/variant on one physical line."""
    return one_line(value).replace("\x00", "")


def collect_glosses(entry):
    glosses = []
    seen = set()

    for sense in entry.get("senses") or []:
        candidates = sense.get("glosses") or sense.get("raw_glosses") or []
        for gloss in candidates:
            gloss = one_line(gloss)
            if gloss and gloss not in seen:
                seen.add(gloss)
                glosses.append(gloss)

    return glosses


def collect_variants(entry, headword):
    variants = []
    seen = {headword.casefold()}

    for form_obj in entry.get("forms") or []:
        form = safe_header(form_obj.get("form"))
        if not form:
            continue

        folded = form.casefold()
        if folded in seen:
            continue

        # A newline is already removed by safe_header. Avoid NULs and
        # pathological empty/control-only values.
        if not form.replace("-", "").strip():
            continue

        seen.add(folded)
        variants.append(form)

    return variants


def make_html_body(glosses, pos_label, include_examples, entry):
    parts = ['<html><div class="elwik">']

    if pos_label:
        parts.append(
            '<div><i>' + html.escape(pos_label, quote=True) + '</i></div>'
        )

    if len(glosses) == 1:
        parts.append(
            '<div>' + html.escape(glosses[0], quote=True) + '</div>'
        )
    else:
        parts.append("<ol>")
        for gloss in glosses:
            parts.append(
                "<li>" + html.escape(gloss, quote=True) + "</li>"
            )
        parts.append("</ol>")

    if include_examples:
        examples = []
        seen_examples = set()
        for sense in entry.get("senses") or []:
            for ex in sense.get("examples") or []:
                text = one_line(ex.get("text"))
                trans = one_line(ex.get("translation"))
                if not text:
                    continue
                pair = (text, trans)
                if pair in seen_examples:
                    continue
                seen_examples.add(pair)
                examples.append(pair)

        if examples:
            parts.append("<div><b>Παραδείγματα:</b></div><ul>")
            for text, trans in examples:
                rendered = "<i>" + html.escape(text, quote=True) + "</i>"
                if trans:
                    rendered += " — " + html.escape(trans, quote=True)
                parts.append("<li>" + rendered + "</li>")
            parts.append("</ul>")

    parts.append(
        '<div><small>Ελληνικό Βικιλεξικό · μέσω kaikki.org</small></div>'
    )
    parts.append("</div>")

    # Critical: one physical line only, so definition text cannot accidentally
    # look like a dictfile @ / & / : control line.
    return "".join(parts)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("input_jsonl", type=Path)
    ap.add_argument("output_df", type=Path)
    ap.add_argument(
        "--include-examples",
        action="store_true",
        help="Include example sentences/translations (larger output).",
    )
    args = ap.parse_args()

    entries_written = 0
    senses_written = 0
    variants_written = 0
    skipped = 0
    unique_headwords = set()

    with open_text(args.input_jsonl) as src, args.output_df.open(
        "w", encoding="utf-8", newline="\n"
    ) as out:
        for lineno, line in enumerate(src, 1):
            line = line.strip()
            if not line:
                continue

            try:
                entry = json.loads(line)
            except json.JSONDecodeError as exc:
                raise SystemExit(
                    f"Invalid JSON on input line {lineno}: {exc}"
                ) from exc

            if entry.get("lang_code") != "en":
                continue

            headword = safe_header(entry.get("word"))
            if not headword:
                skipped += 1
                continue

            glosses = collect_glosses(entry)
            if not glosses:
                skipped += 1
                continue

            pos = one_line(entry.get("pos"))
            pos_label = POS_NAMES.get(pos, pos)

            out.write(f"@ {headword}\n")

            # Variants are legitimate repeatable header lines.
            variants = collect_variants(entry, headword)
            for variant in variants:
                out.write(f"& {variant}\n")
                variants_written += 1

            # Do NOT emit a ": ..." word-info header. POS is placed in the
            # HTML body instead, avoiding the "multiple header infos" failure
            # entirely.
            body = make_html_body(
                glosses, pos_label, args.include_examples, entry
            )
            out.write(body + "\n\n")

            entries_written += 1
            senses_written += len(glosses)
            unique_headwords.add(headword.casefold())

    print(f"Wrote: {args.output_df}")
    print(f"Dictionary entries: {entries_written:,}")
    print(f"Unique headwords:   {len(unique_headwords):,}")
    print(f"Greek glosses:      {senses_written:,}")
    print(f"Lookup variants:    {variants_written:,}")
    print(f"Skipped no-gloss:   {skipped:,}")


if __name__ == "__main__":
    main()
