# SMK-37 Elite: factory MIDI messages

What the keyboard sends with its factory settings (Preset 1), as Live receives it on **"SMK-37 Elite Midi"**.

**Source of truth:** the MIDI Suite export [`presets/MIDI Suite - factory Preset 1.smk37`](<presets/MIDI Suite - factory Preset 1.smk37>), decoded with `python tools/smk37_preset.py "docs/presets/MIDI Suite - factory Preset 1.smk37"`. It agrees with everything the two probes in Live measured (6 Dec 2026, Live 12.4.25b3, `DEBUG_MIDI` 1 and 2).

**Bank names (corrected 7 Dec 2026):** "bank A" in this file = the set the keyboard happened to be in during the probes = the keyboard's own **bank 2**. The export lists **bank 1 first**, so the keyboard's bank 1 = "bank B" here (fader bank 1 = CC 64–67, knob bank 1 = ch 6 CC 48–53 …, pad bank 1 = ch 10 40–43 / ch 2 111–122). From preset Live v3 on, bank 1 is the main set; see [SETUP.md](SETUP.md).

## Map

| Control | Channel | Message | Kind | Verdict for Live |
|---|---|---|---|---|
| Keys | 1 | notes | velocity | ✅ fine. OCT − / + shift the keys only |
| Pitch strip / mod strip | 1 | pitch bend / CC 1 | | ✅ fine |
| **K1–K8** (bank A) | 1 | **CC 30–37** | relative: **69 = right, 1 = left**, one message per click | ✅ ideal for a script (no jumps) |
| **K9–K14** (bank B) | **6** | **CC 48–53** | **absolute** 0–127 | ⚠️ different channel and behaviour from bank A |
| **K15** (bank B) | 1 | CC 38 | relative | ✅ |
| **K16** (bank B) | 1 | **CC 37 = same as K8** | relative | ❌ K8 and K16 can't be told apart |
| **F1–F4** (bank A) | 1 | **CC 68–71** | absolute | ✅ |
| **F5** (bank B) | 1 | **CC 64 = sustain** | absolute | ❌ holds notes on any synth; can't be taken without also taking the real pedal |
| **F6–F8** (bank B) | 1 | **CC 65–67** = portamento, sostenuto, soft pedal | absolute | ❌ some synths react to these |
| ◀ / ▶ | 1 | **CC 56 / CC 57**, 127 press, 0 release | momentary | ✅. The export also attaches MMC Stop / Play SysEx (`F0 7F 7F 06 01/02 F7`); Live ignores MMC |
| **Pads A1–A16** (bank A) | **2** | GM drum notes, see below | velocity, note off | ⚠️ scattered on a Drum Rack (see below) |
| Pads B1–B4 | **10** | notes 40–43, "mode 5" plus an extra message `91 10`…`91 13` | | ❓ purpose unknown (MIDI Suite shows it) |
| Pads B5–B16 | 2 | notes 111–122 | | ⚠️ far above any Drum Rack |
| OCT − / +, KNOB BANK, FADER BANK, ARP, NOTE REPEAT, SCALE, CHORD, GLOBE … | | nothing | internal | can't be used by a script (like the SMC's Shift) |

### Pad bank A notes (GM layout)

| Pad | A1 | A2 | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Note | 40 | 38 | 46 | 44 | 49 | 55 | 51 | 53 | 37 | 36 | 42 | 54 | 48 | 47 | 45 | 43 |
| GM | E-snare | snare | open hat | pedal hat | crash | splash | ride | ride bell | side stick | kick | closed hat | tamb. | hi tom | mid tom | low tom | floor tom |

**Why pads are "sometimes off" on a Drum Rack:** a Drum Rack shows notes 36–51 as a chromatic 4 × 4 grid. The factory pads follow GM instead: kick, snare and hats hit the right sounds in GM-style kits, but the pads are scattered over the grid, and A6, A8, A12 (notes 55, 53, 54) fall outside the 16 visible pads.

The export also contains a **second 16-note pad table**: 40 41 42 43 48 49 50 51 / 36 37 38 39 44 45 46 47. That is a Drum-Rack-friendly layout (two 4 × 2 blocks side by side, chromatic from 36). Probably used by a keyboard mode (drum/sequencer); purpose still unknown.

## What this means (input for Phase 1 and D4)

Fine as is: keys, strips, K1–K8, F1–F4, ◀ ▶, pads on their own channel (2).

"Really off" in factory Preset 1, so a MIDI Suite change is justified by D4:
1. **F5–F8** send pedal CCs 64–67 (F5 = sustain).
2. **K16 duplicates K8**; K9–K14 are absolute on another channel.
3. **Pad layout** vs Drum Rack (decision in Phase 4), and pad bank B (D3).

The rest can stay factory. The script adapts to it.

## Still open (small)
- Which physical row holds pads 1–8.
- What pads B1–B4 ("mode 5", extra message) do.
