# Card Template & TSV Specification

## Note Types

Two separate note types are needed — one per language — because TTS uses different voice locales.

### Hindi Note Type: "Devanagari (Hindi)"

| # | Field Name | Purpose |
|---|-----------|---------|
| 1 | Devanagari | The letter, matra combination, or word in Devanagari script |
| 2 | Transliteration | Romanized phonetic spelling (see transliteration-scheme.md) |
| 3 | English | English sound description (letters) or meaning (words) |

### Marathi Note Type: "Devanagari (Marathi)"

Same 3 fields as Hindi. The only difference is the TTS language tag in the card template.

## Card Templates

### Hindi — Front Template

```html
<div class="devanagari">{{Devanagari}}</div>
{{tts hi_IN speed=0.85:Devanagari}}
```

### Hindi — Back Template

```html
{{FrontSide}}
<hr>
<div class="transliteration">{{Transliteration}}</div>
<div class="english">{{English}}</div>
```

### Marathi — Front Template

```html
<div class="devanagari">{{Devanagari}}</div>
{{tts mr_IN speed=0.85:Devanagari}}
```

### Marathi — Back Template

```html
{{FrontSide}}
<hr>
<div class="transliteration">{{Transliteration}}</div>
<div class="english">{{English}}</div>
```

### Styling (CSS) — same for both

```css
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
```

## Audio: Built-in TTS (All Platforms)

The `{{tts hi_IN speed=0.85:Devanagari}}` tag in the card template tells Anki to read the Devanagari field aloud using the device's built-in text-to-speech engine.

**This works on all platforms with zero plugins:**

| Platform | TTS Engine | Hindi Voice | Marathi Voice |
|----------|-----------|-------------|---------------|
| iPad / iPhone (AnkiMobile) | Apple Speech Synthesis | Lekha (hi-IN) | Auto-detected |
| Android (AnkiDroid) | Google TTS | hi-IN | mr-IN |
| macOS / Windows (Anki Desktop) | System TTS | Depends on OS | Depends on OS |

### Enabling Hindi/Marathi TTS Voices

**iPad / iPhone:**
1. Go to **Settings → Accessibility → Read & Speak → Voices**
   *(On older iOS: Settings → Accessibility → Spoken Content → Voices)*
2. Tap **Hindi** → Download **Lekha** voice (Enhanced quality recommended)
3. Tap **Marathi** → Download the available voice
4. Anki uses these voices automatically
5. **Note:** TTS won't play if the device mute/silent switch is on

**Android:**
1. Go to **Settings → System → Language & Input → Text-to-Speech**
2. Ensure **Google Text-to-Speech** is the default engine
3. Tap the gear icon → **Install voice data**
4. Download **Hindi (India)** and **Marathi** voice packs
5. Anki will use these voices automatically

**Desktop (optional enhancement):**
For higher-quality desktop audio, install AwesomeTTS plugin (code: `1436550454`) and configure Google Cloud TTS voices. The built-in `{{tts}}` tags still work without the plugin.

## TSV File Format

### Columns (tab-separated, in order)

| Column | Maps to Field | Example |
|--------|--------------|---------|
| 1 | Devanagari | क |
| 2 | Transliteration | ka |
| 3 | English | "k" as in kite |
| 4 | Tags | hindi::01-alphabet::02-consonants-1 |

### Encoding

- **UTF-8** (no BOM)
- **Tab-separated** (not comma — Devanagari text may contain commas)
- **No header row** (Anki imports all rows as cards)
- **No quotes** around fields unless the field contains a tab or newline

### File Naming Convention

```
{language}-{stage_number}-{stage_name}.tsv
```

Examples:
- `hindi-01-alphabet.tsv`
- `hindi-02-matras.tsv`
- `hindi-03-2syl-no-matra.tsv`
- `hindi-04-2syl-with-matra.tsv`
- `hindi-05-3syl.tsv`
- `marathi-01-alphabet.tsv` through `marathi-05-3syl.tsv`

### Tag Hierarchy

```
{language}::{stage}::{subgroup}
```

### Generating .apkg Files

Instead of importing TSV files manually, use the `generate-apkg.py` script to create ready-to-import .apkg packages:

```bash
uv run generate-apkg.py              # Creates hindi-devanagari.apkg + marathi-devanagari.apkg
uv run generate-apkg.py --out dist/  # Output to dist/ directory
```

The .apkg files include the card templates, CSS, and TTS tags — the parent just imports the file and everything works.
