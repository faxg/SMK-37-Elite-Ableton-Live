# SMK-37 Elite: factory MIDI messages

What the keyboard sends with its factory settings (Preset 1), as Live receives it on **"SMK-37 Elite Midi"**. Kept as the baseline; the setup in use is in [SETUP.md](SETUP.md).

**Source:** the MIDI Suite export [`presets/MIDI Suite - factory Preset 1.smk37`](<presets/MIDI Suite - factory Preset 1.smk37>), decoded with `python tools/smk37_preset.py "docs/presets/MIDI Suite - factory Preset 1.smk37"`. It agrees with the two probes in Live (6 Dec 2026, Live 12.4.25b3, `DEBUG_MIDI` 1 and 2). Bank 1 / bank 2 = the keyboard's own bank names; the export lists bank 1 first. (During the probes the keyboard happened to be in bank 2.)

## Map

| Control | Channel | Message | Kind | Verdict |
|---|---|---|---|---|
| Keys | 1 | notes | velocity | ✅ OCT − / + shift the keys only |
| Pitch / mod strip | 1 | pitch bend / CC 1 | | ✅ |
| Knob bank 1, knobs 1–6 | **6** | CC 48–53 | **absolute** | ⚠️ other channel, other behaviour |
| Knob bank 1, knobs 7 / 8 | 1 | CC 38 / **CC 37** | relative | ❌ knob 8 = same CC as bank 2's knob 8 |
| Knob bank 2, knobs 1–8 | 1 | CC 30–37 | relative: **69 = right, 1 = left**, one message per click | ✅ ideal for a script |
| Fader bank 1 | 1 | **CC 64–67** (sustain, portamento, sostenuto, soft) | absolute | ❌ the first fader holds notes on any synth |
| Fader bank 2 | 1 | CC 68–71 | absolute | ✅ |
| ◀ / ▶ | 1 | CC 56 / 57, 127 press, 0 release | momentary | ✅ (also MMC Stop / Play SysEx, which Live ignores) |
| Pad bank 1, pads 1–4 | **10** | notes 40–43, "mode 5" + extra message (ch 2 notes 16–19) | | ❓ purpose unknown |
| Pad bank 1, pads 5–16 | 2 | notes 111–122 | | ⚠️ far above any Drum Rack |
| Pad bank 2 | 2 | GM drum notes, see below | velocity | ⚠️ scattered on a Drum Rack |
| OCT, KNOB BANK, FADER BANK, ARP, NOTE REPEAT, SCALE, CHORD, GLOBE … | | nothing | internal | can't be used by a script (like the SMC's Shift) |

### Pad bank 2 notes (GM layout)

| Pad | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Note | 40 | 38 | 46 | 44 | 49 | 55 | 51 | 53 | 37 | 36 | 42 | 54 | 48 | 47 | 45 | 43 |
| GM | E-snare | snare | open hat | pedal hat | crash | splash | ride | ride bell | side stick | kick | closed hat | tamb. | hi tom | mid tom | low tom | floor tom |

**Why pads were "sometimes off" on a Drum Rack:** a Drum Rack shows notes 36–51 as a chromatic 4 × 4 grid. GM scatters the pads over it, and pads 6, 8, 12 (notes 55, 53, 54) fall outside the 16 visible pads.

The export also stores a **second 16-note pad table**: 40 41 42 43 48 49 50 51 / 36 37 38 39 44 45 46 47, a Drum-Rack-friendly layout (two 4 × 2 blocks side by side). Preset Live v3 uses it for pad bank 1.

## Still open (small)
- What pad bank 1's pads 1–4 ("mode 5", extra message) are meant for.
