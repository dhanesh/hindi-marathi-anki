# Hindi & Marathi Anki Flashcards for a 9-Year-Old

## Problem / Motivation
Teaching a 9-year-old who has difficulty grasping languages other than English to read Hindi and Marathi (Devanagari script). Uses a structured, progressive approach that builds confidence through carefully sequenced steps — from individual letters to matras to multi-syllable words.

## Hypothesis
A scaffolded Anki deck progression (alphabet → matras → simple words → complex words) with transliteration, English anchoring, and audio will overcome learning resistance by making each step small enough to feel achievable, while spaced repetition ensures retention.

## Status
`prototyping`

## Created
2026-03-14

---

## Parent Guide

### What You Need

1. **Anki** on your child's device:
   - **iPad / iPhone:** [AnkiMobile](https://apps.apple.com/app/anki-mobile-flashcards/id373493387) (paid, one-time purchase)
   - **Android:** [AnkiDroid](https://play.google.com/store/apps/details?id=com.ichi2.anki) (free)
   - **Desktop:** [Anki](https://apps.ankiweb.net/) (free, for creating/editing decks)
2. **The .apkg deck files** — download from [GitHub Releases](https://github.com/dhanesh/hindi-marathi-anki/releases)

That's it. No plugins needed. Audio works on all platforms using built-in text-to-speech.

### Quick Start (5 minutes)

#### Step 1: Download the .apkg files

Download from the GitHub Releases page:
- `hindi-devanagari.apkg` — Hindi deck (126 cards, 5 stages)
- `marathi-devanagari.apkg` — Marathi deck (129 cards, 5 stages)

#### Step 2: Import into Anki

**On iPad / iPhone (AnkiMobile):**
1. Download the `.apkg` file using Safari
2. Tap the downloaded file → it opens in AnkiMobile automatically
3. Tap **Import** when prompted
4. The deck appears with all 5 stages as sub-decks

**On Android (AnkiDroid):**
1. Download the `.apkg` file
2. Open the file → it opens in AnkiDroid automatically
3. Or: Open AnkiDroid → Menu (⋮) → Import → select the `.apkg` file
4. The deck appears with all 5 stages as sub-decks

**On Desktop (Anki):**
1. Open Anki → **File → Import**
2. Select the `.apkg` file
3. Click Import

#### Step 3: Enable Hindi/Marathi TTS Voice

The cards play audio pronunciation automatically using your device's built-in text-to-speech. You may need to download the voice pack first:

**On iPad / iPhone:**
1. Go to **Settings → Accessibility → Read & Speak → Voices**
   *(On older iOS versions this may be called "Spoken Content" instead of "Read & Speak")*
2. Tap **Hindi** → Download the **Lekha** voice (tap "Enhanced" for better quality)
3. Tap **Marathi** → Download the available Marathi voice
4. Return to AnkiMobile — audio now plays automatically when viewing cards
5. **Important:** Make sure the device mute/silent switch is OFF, or TTS won't play

**On Android:**
1. Go to **Settings → System → Language & Input → Text-to-Speech Output**
2. Ensure **Google Text-to-Speech** is selected as the preferred engine
3. Tap the gear icon next to it → **Install voice data**
4. Download **Hindi (India)** and **Marathi** voice packs
5. Return to AnkiDroid — audio now plays automatically

**On Desktop (macOS):**
1. Go to **System Settings → Accessibility → Spoken Content → System Voice → Manage Voices**
2. Download Hindi voice (Lekha)
3. Anki uses system voices automatically

**On Desktop (Windows):**
1. Go to **Settings → Time & Language → Speech**
2. Under "Manage voices", add Hindi
3. Anki uses system voices automatically

### Adjusting TTS Speed

The cards default to `speed=0.6` (slower than normal). If pronunciation sounds too fast or too slow, you can adjust it directly on the iPad without rebuilding:

1. Open AnkiMobile → tap any deck → tap the **gear icon** → **Card Template**
2. In the **Front Template**, find `speed=0.6` in the line `{{tts hi_IN speed=0.6:Devanagari}}`
3. Change the number:
   - **0.4** = very slow (good for first time hearing new letters)
   - **0.6** = slow and clear (default — recommended for learning)
   - **0.8** = moderate
   - **1.0** = normal speaking speed
4. Tap **Done** to save

You can set different speeds for Hindi and Marathi decks since they have separate card templates.

### How to Pace the Stages

**Start with Stage 1 (Alphabet) only.** Hide or suspend the later stages until your child is ready.

**To hide stages in AnkiMobile:**
1. Tap the deck name → see the sub-deck list
2. Study only "01 Alphabet" — don't tap the parent deck (which shows all stages)

**To hide stages in AnkiDroid:**
1. Long-press a sub-deck → Options → set "New cards/day" to 0 for stages you haven't started

#### Recommended Settings
- **New cards per day:** 10 (start with 5 if your child finds it hard)
- **Maximum reviews per day:** 50
- **Study time:** 10-15 minutes per session, once or twice daily

#### When to Move to the Next Stage

Move to the next stage when your child:
- Gets **80% or more** correct on review cards in the current stage
- Can look at a letter and say its sound **without hesitation**
- Has been reviewing the current stage for **at least 1 week**

Don't rush. It's better to over-review than to move on too quickly.

#### Stage Progression

| Stage | What It Teaches | Cards (H/M) | Prerequisites |
|-------|----------------|-------------|---------------|
| 01 Alphabet | Individual vowels and consonants | 49 / 49 | None |
| 02 Matras | Vowel signs attached to consonants | 32 / 35 | Mastery of Stage 1 |
| 03 Simple Words | 2-letter words without matras | 15 / 15 | Mastery of Stages 1-2 |
| 04 Words with Matras | Words using matra combinations | 15 / 15 | Mastery of Stages 1-3 |
| 05 Longer Words | 3+ letter words combining all skills | 15 / 15 | Mastery of Stages 1-4 |

### Tracking Your Child's Progress

**On iPad / iPhone (AnkiMobile):**
- Tap the gear icon on a deck → **Statistics** to see accuracy and learning curves
- Each stage is a sub-deck — you can see card counts and completion per stage

**On Android (AnkiDroid):**
- Tap a deck → Menu (⋮) → **Statistics**
- Use the **Card Browser** to filter by tags like `hindi::01-alphabet::01-vowels`

**Rule of thumb:** If accuracy drops below 70% on reviews, your child has too many new cards. Reduce "new cards per day" or pause new cards entirely until reviews catch up.

### Tips for a Child with Language Difficulty

- **Keep sessions short:** 10 minutes is better than 30 minutes of frustration
- **Celebrate small wins:** "You remembered 8 out of 10!" is a win
- **Use the audio:** Have your child repeat the sound out loud after hearing it
- **Don't test, play:** Frame it as a game, not a test. "Let's see how many you remember today!"
- **One language at a time:** Start with either Hindi or Marathi, not both. Add the second when the first feels comfortable
- **Pair with real life:** Point out Devanagari letters on food labels, signs, or books at home

### Card Counts by Sub-Group

#### Hindi (126 cards total)

| Stage | Sub-group | Cards | Content |
|-------|-----------|-------|---------|
| 01 Alphabet | vowels | 14 | अ आ इ ई उ ऊ ऋ ए ऐ ओ औ अँ अं अः |
| 01 Alphabet | consonants-1 | 10 | क ख ग घ ङ च छ ज झ ञ |
| 01 Alphabet | consonants-2 | 12 | ट ठ ड ढ ड़ ढ़ ण त थ द ध न |
| 01 Alphabet | consonants-3 | 13 | प फ ब भ म य र ल व श ष स ह |
| 02 Matras | 3 sub-groups | 32 | Matras on क, then mixed consonants |
| 03-05 Words | 3 stages | 45 | 15 words per stage |

#### Marathi (129 cards total)

| Stage | Sub-group | Cards | Content |
|-------|-----------|-------|---------|
| 01 Alphabet | vowels | 15 | अ आ इ ई उ ऊ ऋ ए ऐ ओ औ ॲ ऑ अं अः |
| 01 Alphabet | consonants-1 | 10 | क ख ग घ ङ च छ ज झ ञ |
| 01 Alphabet | consonants-2 | 10 | ट ठ ड ढ ण त थ द ध न |
| 01 Alphabet | consonants-3 | 14 | प फ ब भ म य र ल ळ व श ष स ह |
| 02 Matras | 3 sub-groups | 35 | Matras on क (incl. कॅ कॉ), then mixed |
| 03-05 Words | 3 stages | 45 | 15 words per stage (showcases ळ) |

---

## File Inventory

### Deck Packages (.apkg) — Ready to Import
- `hindi-devanagari.apkg` — 126 cards (5 sub-decks, built-in TTS)
- `marathi-devanagari.apkg` — 129 cards (5 sub-decks, built-in TTS)

Download from [GitHub Releases](../../releases). These include card templates, styling, and TTS configuration — just import and go.

### Source TSV Files (for editing/customization)
- `hindi-01-alphabet.tsv` through `hindi-05-3syl.tsv`
- `marathi-01-alphabet.tsv` through `marathi-05-3syl.tsv`

### Generating .apkg from Source

If you edit the TSV files and want to regenerate the .apkg packages:

```bash
# Requires Python 3.10+ and uv
uv run generate-apkg.py              # Creates both .apkg files
uv run generate-apkg.py --out dist/  # Output to dist/ directory
```

Or push a tag to trigger the GitHub Action:
```bash
git tag anki-v1.0
git push origin anki-v1.0
# → GitHub Action builds .apkg files and creates a release
```

### Reference Files
- `transliteration-scheme.md` — Complete letter-to-romanization mapping
- `card-template.md` — Note types, card templates, TTS setup, and TSV format spec
- `generate-apkg.py` — Script to convert TSV → .apkg (uses `genanki`)

## Scope & Limitations

This deck covers **basic Devanagari** only:
- Individual vowels and consonants (including ड़/ढ़ for Hindi, ॲ/ऑ/ळ for Marathi)
- Matras (vowel signs) on consonants
- Simple words (2-3 syllables)

**Not included (advanced topics for a future deck):**
- Conjunct consonants (संयुक्ताक्षर) like क्ष, त्र, ज्ञ
- Half-letters and ligatures
- Numbers in Devanagari
- Grammar or sentence structure

## Related Ideas
- (none yet)
