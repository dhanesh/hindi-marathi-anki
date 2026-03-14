#!/usr/bin/env python3
"""Generate Anki .apkg files from TSV flashcard data.

Creates two .apkg packages:
  - hindi-devanagari.apkg  (5 sub-decks, ~126 cards)
  - marathi-devanagari.apkg (5 sub-decks, ~129 cards)

Usage:
  uv run generate-apkg.py              # Generate both .apkg files
  uv run generate-apkg.py --out dist/  # Output to dist/ directory

Requires: genanki (installed via requirements.txt or uv)
"""
# /// script
# requires-python = ">=3.10"
# dependencies = ["genanki>=0.13.0"]
# ///

import argparse
import csv
import hashlib
import sys
from pathlib import Path

import genanki

# ---------------------------------------------------------------------------
# Stable IDs — deterministic so .apkg files are reproducible
# ---------------------------------------------------------------------------

def stable_id(name: str) -> int:
    """Generate a stable integer ID from a string name."""
    return int(hashlib.md5(name.encode()).hexdigest()[:8], 16)


# ---------------------------------------------------------------------------
# CSS — shared styling for all cards
# ---------------------------------------------------------------------------

CARD_CSS = """\
.card {
  font-family: sans-serif;
  text-align: center;
  background: #fffef5;
  color: #333;
  padding: 20px;
}

.devanagari {
  font-size: 72px;
  font-family: "Noto Sans Devanagari", "Devanagari Sangam MN", "Mangal", sans-serif;
  margin: 20px 0;
  color: #1a1a2e;
  line-height: 1.4;
}

.transliteration {
  font-size: 32px;
  color: #e94560;
  margin: 10px 0;
  font-weight: bold;
}

.english {
  font-size: 20px;
  color: #666;
  font-style: italic;
  margin: 10px 0;
}

hr {
  border: 1px solid #ddd;
  margin: 15px 40px;
}
"""

# ---------------------------------------------------------------------------
# Note models — one per language (different TTS locale)
# ---------------------------------------------------------------------------

def make_model(language: str, tts_locale: str) -> genanki.Model:
    """Create an Anki note model with built-in TTS for the given language."""
    return genanki.Model(
        stable_id(f"devanagari-{language}-model-v2"),
        f"Devanagari ({language.title()})",
        fields=[
            {"name": "Devanagari"},
            {"name": "Transliteration"},
            {"name": "English"},
        ],
        templates=[
            {
                "name": "Recognition",
                "qfmt": (
                    '<div class="devanagari">{{Devanagari}}</div>\n'
                    f"{{{{{tts_tag(tts_locale)}}}}}"
                ),
                "afmt": (
                    "{{FrontSide}}\n"
                    "<hr>\n"
                    '<div class="transliteration">{{Transliteration}}</div>\n'
                    '<div class="english">{{English}}</div>'
                ),
            }
        ],
        css=CARD_CSS,
    )


def tts_tag(locale: str) -> str:
    """Build Anki's built-in TTS template tag."""
    return f"tts {locale} speed=0.85:Devanagari"


HINDI_MODEL = make_model("hindi", "hi_IN")
MARATHI_MODEL = make_model("marathi", "mr_IN")

# ---------------------------------------------------------------------------
# Stage configuration
# ---------------------------------------------------------------------------

STAGES = [
    ("01-alphabet", "01 Alphabet"),
    ("02-matras", "02 Matras"),
    ("03-2syl-no-matra", "03 Simple Words"),
    ("04-2syl-with-matra", "04 Words with Matras"),
    ("05-3syl", "05 Longer Words"),
]

LANGUAGES = {
    "hindi": {"model": HINDI_MODEL, "deck_prefix": "Hindi"},
    "marathi": {"model": MARATHI_MODEL, "deck_prefix": "Marathi"},
}

# ---------------------------------------------------------------------------
# TSV reading
# ---------------------------------------------------------------------------

def read_tsv(path: Path) -> list[dict]:
    """Read a TSV file and return rows as dicts."""
    rows = []
    with open(path, encoding="utf-8") as f:
        reader = csv.reader(f, delimiter="\t")
        for line in reader:
            if len(line) >= 3:
                rows.append(
                    {
                        "devanagari": line[0].strip(),
                        "transliteration": line[1].strip(),
                        "english": line[2].strip(),
                        "tags": line[3].strip() if len(line) > 3 else "",
                    }
                )
    return rows


# ---------------------------------------------------------------------------
# Package generation
# ---------------------------------------------------------------------------

def build_package(language: str, tsv_dir: Path) -> genanki.Package:
    """Build an Anki package for a language from its TSV files."""
    config = LANGUAGES[language]
    model = config["model"]
    prefix = config["deck_prefix"]

    top_deck_id = stable_id(f"{prefix}-top-deck")
    top_deck = genanki.Deck(top_deck_id, prefix)

    all_decks = [top_deck]
    notes_added = 0

    for stage_slug, stage_name in STAGES:
        tsv_path = tsv_dir / f"{language}-{stage_slug}.tsv"
        if not tsv_path.exists():
            print(f"  WARNING: {tsv_path.name} not found, skipping")
            continue

        deck_name = f"{prefix}::{stage_name}"
        deck_id = stable_id(deck_name)
        deck = genanki.Deck(deck_id, deck_name)

        rows = read_tsv(tsv_path)
        for row in rows:
            tags = row["tags"].replace("::", " ").split() if row["tags"] else []
            note = genanki.Note(
                model=model,
                fields=[row["devanagari"], row["transliteration"], row["english"]],
                tags=tags,
            )
            deck.add_note(note)
            notes_added += 1

        all_decks.append(deck)
        print(f"  {stage_name}: {len(rows)} cards from {tsv_path.name}")

    package = genanki.Package(all_decks)
    print(f"  Total: {notes_added} cards")
    return package


def main():
    parser = argparse.ArgumentParser(description="Generate Anki .apkg files from TSV data")
    parser.add_argument("--out", default=".", help="Output directory for .apkg files")
    parser.add_argument(
        "--tsv-dir",
        default=None,
        help="Directory containing TSV files (default: same as script)",
    )
    args = parser.parse_args()

    script_dir = Path(__file__).parent
    tsv_dir = Path(args.tsv_dir) if args.tsv_dir else script_dir
    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)

    for language in LANGUAGES:
        print(f"\nBuilding {language.title()} deck...")
        package = build_package(language, tsv_dir)
        out_path = out_dir / f"{language}-devanagari.apkg"
        package.write_to_file(str(out_path))
        print(f"  Written: {out_path}")

    print("\nDone! Import the .apkg files into Anki.")


if __name__ == "__main__":
    main()
