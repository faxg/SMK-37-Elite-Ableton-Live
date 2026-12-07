# Phase 1: control model (proposal 6 Dec 2026, decisions 7 Dec 2026)

## Decisions so far (7 Dec)
- **Q1:** simple. K1–K8 = page 1 of the selected device, even when that duplicates the faders (same as the SMC's Device mode). Can be revisited.
- **Q2: nothing.** If the Sound has no macros, the faders pass straight through to the track.
- **Q3/Q4: action pads** on pad bank B (proposal below), expected to change later. Works with the **factory** bank B notes (ch 10 notes 40–43 and their extra message, ch 2 notes 111–122), so M4 isn't needed: the script takes exactly those notes.
- **M1, M2 and M3 accepted** → [`midi-suite/MIDI Suite - SMK-37 Elite Live v3.smk37`](../midi-suite/MIDI%20Suite%20-%20SMK-37%20Elite%20Live%20v3.smk37), built by `tools/smk37_preset.py --build-live`. F5–F8 → Pigments amp envelope A D S R ([`pigments/Pigments - SMK-37 Elite v3.pgtmidi`](../pigments/Pigments%20-%20SMK-37%20Elite%20v3.pgtmidi)). Versions of all three parts: [SETUP.md](SETUP.md).
- **M1 (decided 7 Dec, option A below):** the user would like F1–F4 = Macro 1–4 and the other fader bank = Macro 1–4 again or the amp envelope, and is worried about clashing with defaults. The clash is the factory bank itself: CC 64–67 are pedal messages (64 = sustain, which every synth obeys, Pigments included, whatever its MIDI setup says). See the open question at the end.
- **M4 not needed** (see Q4).

Builds on D1–D6 in [PLAN.md](PLAN.md) and the factory map in [FACTORY.md](FACTORY.md). Items marked **Q** are open questions for the user; the rest is proposed as the default.

## Two anchors on every track

| Anchor | What it is | Who uses it |
|---|---|---|
| **Sound** | The track's instrument: the first instrument or Instrument Rack (on audio tracks: the first Audio Effect Rack) | **Faders** (D2) |
| **Focus** | The selected device (Live's blue hand: VST, effect, rack). Selecting a track lands on the device last selected there, usually the instrument | **Knobs** (D1) |

The SMK never moves the selection in Session or Arrangement. Changing the focus inside a track (which device the knobs control) is a separate question, see Q3.

## Controls

| Control | Message | Proposal |
|---|---|---|
| Keys, pitch, mod, pedal | ch 1 notes, PB, CC 1, CC 64 | untouched → the track |
| **K1–K8** | CC 30–37 ch 1, relative (factory) | **Focus, page 1**: rack Macros 1–8 · plug-in Configured 1–8 · Live device bank 1 (Live's own best-of list) |
| **K9–K16** | *MIDI Suite change M2:* CC 38–45 ch 1, relative | **Focus, page 2**: Macros 9–16 · Configured 9–16 · bank 2 |
| **F1–F4** | CC 68–71 ch 1 (factory) | **Sound Macros 1–4** |
| **F5–F8** | *MIDI Suite change M1:* CC 72–75 ch 1 | **Sound Macros 5–8** |
| ◀ ▶ | CC 56 / 57 (factory) | **previous / next preset in the plug-in** (D5; Pigments via its MIDI setup). The script doesn't take them |
| Pads bank A | *MIDI Suite change M3:* ch 2, Drum Rack layout | notes → the track |
| Pads bank B | *MIDI Suite change M4:* ch 3 | Q4 |

### Fall-through (works with and without macros)

The script only takes a fader's CC when it has a target for it. If the Sound has no macros (for example a bare Pigments without rack template and without Configured parameters), the script releases CC 68–75 and they reach the track, where **Pigments' own MIDI setup** handles them (D6). So F1–F8 always do something on Pigments, with or without the rack template.

| Sound on the track | F1–F4 | F5–F8 |
|---|---|---|
| Pigments in the rack template | rack Macros 1–4 (→ Pigments Macro 1–4) | rack Macros 5–8 |
| bare Pigments | fall-through → Pigments Macro 1–4 | fall-through → Pigments MIDI setup v2 (see below) |
| Instrument Rack with mapped macros (15 ARP/KEYS, 17 SAMPLER, 5 DRUMS) | Macros 1–4 | Macros 5–8 |
| Native synth without rack (Meld on 9 BASSLINE, Drift) | Q2 | Q2 |
| Drum Rack without macros (4 KICK, 6 PERC) | Q2 | Q2 |
| Audio track | first Audio Effect Rack's Macros 1–4 | Macros 5–8 |

Faders on the script path use value scaling (catch-up, no jumps) and write automation. On the Pigments path, Pigments' own "Fader Mode: Scale" does the same.

### Pigments: one layout on both paths

| Fader | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 |
|---|---|---|---|---|---|---|---|---|
| Pigments (rack template Macros 1–8 = MIDI setup v2) | Macro 1 | Macro 2 | Macro 3 | Macro 4 | F1 Cutoff | F1 Resonance | Env Amp Attack | Env Amp Release |

The rack template and the Pigments MIDI setup v2 (CC 72–75 → param 165, 166, 5, 8) use the same order, so the faders mean the same thing with or without the script.

## MIDI Suite changes (only where the factory map is really off, D4)

| # | Control | Factory | Change to | Why |
|---|---|---|---|---|
| M1 | F5–F8 | CC 64–67 (pedal CCs; F5 = sustain) | **CC 72–75**, ch 1 | sustain on a fader; continues F1–F4's CC 68–71 |
| M2 | K9–K16 | ch 6 CC 48–53 absolute, CC 38, CC 37 (= K8) | **CC 38–45, ch 1, relative** like K1–K8 | K16 duplicates K8; bank B behaves differently. K15 keeps its CC 38 |
| M3 | Pads A1–A16 | GM notes (scattered) | **36–51 in Drum Rack order**, ch 2: top row 40 41 42 43 48 49 50 51, bottom row 36 37 38 39 44 45 46 47 | the two 4 × 2 halves of a Drum Rack's 4 × 4 grid side by side; the keyboard already stores this layout as its second pad table |
| M4 | Pads B1–B16 | ch 10 40–43 (+ extra message), ch 2 111–122 | **36–51 on ch 3** | a channel of their own, so the script can take the whole bank without touching drum notes (Q4) |

Unchanged: keys, strips, K1–K8, F1–F4, ◀ ▶. Claude can write the edited preset as a `.smk37` file to import (the factory export is the backup).

## Questions

- **Q1 Knobs on a rack that the faders already hold.** With Pigments in its rack template selected, K1–K8 would show rack Macros 1–8, the same as F1–F8. Option a: keep it (simple, same as the SMC's Device mode). Option b: knobs skip what the faders hold (K1–K8 = Macros 9–16).
- **Q2 Faders when the Sound has no macros** (Meld, Drift, bare Drum Rack). Option a: Live's bank 1 of the device (F1–F8 = its first 8 parameters). Option b: nothing (fall-through). Option c: Drum Rack = selected pad Volume / Tune / Decay / Tone, synths = amp envelope (the v0.2 idea).
- **Q3 Moving the focus inside a track** (which device the knobs control) from the SMK: needs pad bank B or nothing (mouse / SMC).
- **Q4 Pad bank B** (D3): proposal = action pads on ch 3, two rows:
  - Row 1, the device: focus ◀ ▶ (previous / next device on this track), knob page ◀ ▶ (for big plug-ins), device on/off, Macro Variation ◀ ▶, randomize macros.
  - Row 2, capture: Capture MIDI, Undo, Redo, Quantize 1/16, Session Record, Metronome, Tap tempo, (free).
  - Alternative: Drum Rack pads 17–32 (notes 52–67) for bigger kits.

## The second fader bank (M1): option A chosen

| Option | Fader bank with CC 68–71 (factory) | Other fader bank | MIDI Suite |
|---|---|---|---|
| A (recommended) | Macro 1–4 | **Amp envelope A D S R**, after moving it to CC 72–75 | M1 |
| B | Macro 1–4 | unused (CC 64 would hold notes; 65–67 can confuse some synths) | none |
