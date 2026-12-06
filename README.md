# SMK37 Instrument: M-VAVE SMK-37 Elite as a track instrument for Ableton Live 12

An unofficial Ableton Live control-surface script for the **M-VAVE SMK-37 Elite** (37 keys, 16 RGB pads, 8 endless knobs × 2 banks, 4 faders × 2 banks).

Most keyboard scripts turn the controller into a second remote for Live: arrows, transport, track banks. This one does the opposite. The SMK is **only an instrument**: it never navigates, and every control acts on the **selected track**. Arm a track and play; the knobs, faders and pads already shape that track's sound.

- **Keys, pads, wheels and pedal go straight to the track.** The script never touches notes (except the optional second pad bank).
- **Knobs lock to the track's instrument**, not to Live's blue hand: rack Macros 1–16, a plug-in's Configured parameters, or Live's best-of bank. Racks inside racks are found too.
- **Faders 1–4 = Macros 1–4**: Pigments' four macros (also when Pigments sits in a rack), or a rack's Macros 1–4. Without macros: the selected Drum Rack pad's Volume, Tune, Decay, Tone, or the synth's envelope.
- **Faders 5–8 = FX**: an "SMK FX" Audio Effect Rack's macros, else the effects' Dry/Wet, else the sends.
- **◀ ▶ = Macro Variations** (sound snapshots). **Pad bank B** = Capture MIDI, Session Record, Undo, Redo, Quantize, Randomize, Store variation, Metronome, Variations 1–8.
- No jumps: absolute controls catch up smoothly. Every move writes automation.

Designed to sit next to [SMC-Mixer Ring](https://github.com/faxg/SMC-Mixer-Ableton-Live), which does the navigation and Push-style auto-arm. It works alone too (`AUTO_ARM = True`).

![SMK-37 Elite layout in Live](docs/layout.png)

**The why and how:** [docs/CONCEPT.md](docs/CONCEPT.md) (principles, per-instrument behaviour, macro conventions, workflow). **Where we are:** [docs/PLAN.md](docs/PLAN.md) (decisions and phases). **What has to match:** [docs/SETUP.md](docs/SETUP.md) (MIDI Suite preset × Pigments MIDI config × Live).

> **Status: v0.2, not yet tested on hardware.** The SMK-37 Elite's factory MIDI messages aren't documented, so step 1 below is a probe. The goal is to keep the factory settings wherever they already work and only change what doesn't.

## Requirements
- Ableton Live 12 (written for Live 12.4, Windows 11). Uses Live's legacy `_Framework`, which Live 12 still ships.
- M-VAVE SMK-37 Elite over USB, with the **MIDI Suite preset** from [docs/MIDI_SUITE.md](docs/MIDI_SUITE.md).

## Install
1. Copy the folder **`SMK37_Instrument`** into your User Library's `Remote Scripts` folder (Live → Settings → Library → *Location of User Library*; with OneDrive usually `C:\Users\<you>\OneDrive\Documents\Ableton\User Library\Remote Scripts\`).
2. Restart Live.
3. **Settings → Link, Tempo & MIDI:**
   - A free Control Surface slot: **SMK37_Instrument**, Input **SMK-37 Elite** (the first port), Output **None**.
   - MIDI Ports → In: SMK-37 Elite: **Track on** (keys and pads play the armed track) and **Remote on**.
4. Remove any old MIDI-map assignments of the SMK knobs/faders (MIDI Map mode), or moves arrive twice.
5. The status bar shows `SMK37 Instrument v0.1: ready`, then `SMK: <track> > <device> | …` whenever you select a track.

## First run: probe the messages
1. In `SMK37Instrument.py` set `DEBUG_MIDI = True`, restart Live.
2. Touch every knob (both knob banks), every fader (both fader banks), ◀ ▶, and pad bank B.
3. Quit Live and search `Log.txt` (`%APPDATA%\Ableton\Live x.x.x\Preferences\Log.txt`) for `SMK37:`.
4. Fix the constants at the top of the script (channel, CC numbers, `KNOB_MODE`, pad notes), set `DEBUG_MIDI = False`, restart Live.

While `DEBUG_MIDI` is on, the script logs every CC (mod strip and pedal still reach the track) and every pad note, so the pads are silent during the probe; the keys keep playing.

## Layout

| Control | Function on the selected track |
|---|---|
| **K1–K8** | Sound page 1: rack Macros 1–8 · plug-in Configured 1–8 (without Macro 1–4, which are on the faders) · Live device best-of bank |
| **K9–K16** (Knob Bank) | Sound page 2: Macros 9–16 · Configured 9–16 · bank 2 |
| **F1–F4** | Macros 1–4: Pigments Macro 1–4 (Configured) · rack Macros 1–4 if mapped · else Drum Rack selected pad Volume, Tune, Decay, Tone · else envelope A D S R |
| **F5–F8** (Fader Bank) | FX: first Audio Effect Rack's Macros 1–4 › Dry/Wet of the first 4 effects › Sends A–D |
| **◀ ▶** | Previous / next Macro Variation of the instrument rack |
| **Pads bank A** | Notes 36–51 to the track (Drum Rack pads, Simpler slices, notes) |
| **Pads bank B** | 1 Capture MIDI · 2 Session Record · 3 Undo · 4 Redo · 5 Quantize clip 1/16 · 6 Randomize macros · 7 Store variation · 8 Metronome · 9–16 Variation 1–8 |
| Keys, strips, pedal, Octave, Scale, Chord, Arp, Note Repeat | Untouched (track / onboard) |

## Settings
At the top of `SMK37_Instrument/SMK37Instrument.py`:

| Setting | Default | Meaning |
|---|---|---|
| `CTRL_CH` | `15` (= MIDI ch 16) | Channel of knobs, faders, ◀ ▶ (0-based) |
| `KNOB_CCS` / `FADER_CCS` | 102–117 / 20–27 | CCs of K1–K16 / F1–F8 |
| `LEFT_CC`, `RIGHT_CC` | 28, 29 | ◀ ▶ |
| `KNOB_MODE` | `'absolute'` | or `'relative_twos'`, `'relative_offset'`, `'relative_signed'` |
| `KNOB_SENSITIVITY` | `1.0` | Relative knobs: 1.0 ≈ full range in 128 clicks |
| `PAD_CH`, `ACTION_PAD_NOTES` | `9`, 52–67 | Pad bank B (channel 10) |
| `ACTION_PADS` | `True` | `False` = pad bank B plays notes like bank A |
| `AUTO_ARM` | `False` | Push-style auto-arm (leave off when SMC-Mixer Ring runs) |
| `SHOW_VALUES` | `True` | Status bar shows parameter values while you turn |
| `PICKUP_WINDOW` | `0.03` | How close an absolute control must be to count as caught |
| `DEBUG_MIDI` | `False` | Log all incoming messages to `Log.txt` |

## Development
`python tests/test_smk37_instrument.py` runs the unit tests against a small fake Live API (no Live needed). Then copy `SMK37_Instrument` to the Remote Scripts folder and restart Live.

## Troubleshooting
- **Keys don't play:** the track isn't armed, or SMK In has *Track* off.
- **Knobs do nothing:** CCs/channel don't match the script (run the probe), or Remote is off on the SMK input.
- **Knobs move two things:** an old MIDI-map assignment is still there.
- **A pad in bank B plays a note instead of an action:** `ACTION_PAD_NOTES` / `PAD_CH` don't match.
- **F1–F4 do nothing on Pigments:** Macro 1–4 must be in its Configured parameters (Configure in Live's device header).
- **Pads hit the wrong drums:** the pads don't send notes 36–51 in Drum Rack order (or the octave buttons moved them). Set the pad notes in MIDI Suite; OCT − and OCT + together resets the octave.

## Notes
- Unofficial; not affiliated with M-VAVE or Ableton. Uses Live's undocumented Python remote-script API, which can change between Live versions.
- Developed with Claude (Anthropic) for a home-studio setup.

## License
MIT. See [LICENSE](LICENSE).
