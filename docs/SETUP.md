# Setup: three parts that depend on each other

The SMK only works as intended when all three parts match. **Change one → check the other two.**

| # | Part | Where it lives | Current version | File in this repo |
|---|---|---|---|---|
| 1 | **MIDI Suite preset** (what the keyboard sends) | on the keyboard, written by M-VAVE MIDI Suite | **SMK-37 Elite Live v3** (7 Dec 2026) | [`midi-suite/MIDI Suite - SMK-37 Elite Live v3.smk37`](../midi-suite/MIDI%20Suite%20-%20SMK-37%20Elite%20Live%20v3.smk37) · factory backup: [`docs/presets/MIDI Suite - factory Preset 1.smk37`](<presets/MIDI Suite - factory Preset 1.smk37>) |
| 2 | **Pigments MIDI config** (what Pigments does with CCs it receives) | Pigments → MIDI tab → MIDI Config; applies to every Pigments instance | **SMK-37 Elite v3** (7 Dec 2026) | [`pigments/Pigments - SMK-37 Elite v3.pgtmidi`](../pigments/Pigments%20-%20SMK-37%20Elite%20v3.pgtmidi) |
| 3 | **Live** (which messages reach the track, which the script takes) | Settings → Link, Tempo & MIDI; the script in Remote Scripts; track inputs; rack templates | script **v0.2** in a Control Surface slot (takes none of the Live v3 messages, so everything passes through); Pigments rack template: not built yet | `SMK37_Instrument/` |

### Bank names
Bank 1 / bank 2 are the keyboard's own names (KNOB BANK, FADER BANK, both together for the pads). **Bank 1 is the main set** in every preset from Live v3 on: K1–K8, F1–F4 (Macros), drum pads. MIDI Suite files list bank 1 first.

### Rules that tie them together
- **Part 1 ↔ 3:** the script's MIDI numbers (top of `SMK37Instrument.py`) must equal the preset's. Regenerate the preset with `python tools/smk37_preset.py --build-live "docs/presets/MIDI Suite - factory Preset 1.smk37" "midi-suite/MIDI Suite - SMK-37 Elite Live v3.smk37"`.
- **Part 1 ↔ 2:** Pigments' config listens to the preset's CCs. A CC that changes in the preset must change in the config.
- **Pigments: one CC per parameter.** If a config maps two CCs to the same parameter, only the last one in the file works (that's why CC 74 → Amp Sustain failed in v2: Generic's CC 79 → Amp Sustain came later). `Pigments - … .pgtmidi` files are checked for duplicates when generated.
- **Part 2 ↔ 3:** a CC the script takes never reaches Pigments (Live's Remote input consumes it). The script must **never take CC 56 / 57** (preset browsing, D5). For the faders, the script takes CC 68–75 only when the track's Sound has macros; otherwise they fall through to Pigments' config (D6, D7).
- **Live MIDI ports:** "SMK-37 Elite Midi" In: **Track on** (keys, pads, and every CC the script doesn't take reach the armed track) + **Remote on** (the script). Tracks' MIDI From: All Ins / All Channels (keys on ch 1, pads on ch 2 and 10).

## Every control end to end

| SMK control | Part 1: sends (Live v3) | Part 3: Live today (script v0.2) | Part 3: planned (script v0.3) | Part 2: Pigments (SMK-37 Elite v3) |
|---|---|---|---|---|
| Keys | notes ch 1 | → track | → track | plays |
| Pitch / mod strip | PB / CC 1, ch 1 | → track | → track | pitch / mod wheel |
| Sustain pedal | CC 64 ch 1 | → track | → track | sustain |
| K1–K8 | CC 30–37 ch 1, relative | → track (ignored) | **script**: selected device, page 1 | — |
| K9–K16 | **CC 38–45** ch 1, relative (M2) | → track (ignored) | **script**: selected device, page 2 | — |
| F1–F4 | CC 68–71 ch 1 | → track | script if the Sound has macros (rack Macros 1–4), else → track | **Macro 1–4** |
| F5–F8 | **CC 72–75** ch 1 (M1) | → track | script if the Sound has macros (rack Macros 5–8), else → track | **Env Amp Attack, Decay, Sustain, Release** |
| ◀ / ▶ | CC 56 / 57 ch 1 | → track | → track (never taken) | **previous / next preset** |
| Pad bank 1 | notes 36–51 ch 2, Drum Rack order (M3) | → track | → track | plays (low notes) |
| Pad bank 2, pads 1–4 | notes 40–43 ch 10 (+ note 16–19 ch 2) | → track | **script**: action pads | plays (if hit) |
| Pad bank 2, pads 5–16 | notes 111–122 ch 2 | → track | **script**: action pads | plays very high notes (if hit) |

Note: CC 72–75 are "sound controller" numbers that other plug-ins may also listen to (74 is often filter cutoff). Without the script, F5–F8 can move something in other VSTs too.

## Test round 2 (now: parts 1 + 2, script not involved)

1. MIDI Suite: import **MIDI Suite - SMK-37 Elite Live v3.smk37** and send it to the keyboard (factory export = backup). If MIDI Suite refuses the file, stop and report.
2. Pigments (14 MELODY): MIDI tab → import **Pigments - SMK-37 Elite v3.pgtmidi**, select it as MIDI Config, Fader Mode stays **Scale**.
3. Check in Pigments:
   - Fader bank 1: F1–F4 move Macro 1–4. Fader bank 2: Amp Attack, Decay, **Sustain**, Release. No notes hang when moving faders.
   - Knob bank 1 / 2 and pad bank 1 / 2: bank 1 is the main one (drum pads on bank 1).
   - ◀ ▶ step through presets.
4. Check on a Drum Rack (4 KICK or 6 PERC): pads play the Drum Rack's 16 visible pads; note which pad plays C1 (36): bottom left = rows are right, top left = rows swapped.
5. Knobs: nothing yet (the script isn't adapted). That's expected.

## Test log

| Date | Part 1 | Part 2 | Part 3 | Result |
|---|---|---|---|---|
| 6 Dec | factory | Generic / user mapping | no script | keys fine; pads scattered on Drum Racks; knobs/faders mostly do nothing |
| 7 Dec | Live v2 | SMK-37 Elite v2 | script v0.2 (passes everything) | Macro 1–4 and amp envelope work, but **banks swapped** (fader bank 1 = envelope, bank 2 = macros: bank 1 is the file's first half) and **Amp Sustain (CC 74) dead** (Pigments keeps one CC per parameter; Generic's CC 79 won). Fixed in v3 |
| | Live v3 | SMK-37 Elite v3 | script v0.2 (passes everything) | *pending* |
