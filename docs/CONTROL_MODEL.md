# Control model (Phase 1, decided 7 Dec 2026)

What every control does. Decisions D1–D9 are in [PLAN.md](PLAN.md); the MIDI numbers come from [`tools/smk_map.py`](../tools/smk_map.py) and are listed per part in [SETUP.md](SETUP.md). Bank 1 / bank 2 are the keyboard's own bank names; bank 1 is the main set.

## Two anchors on every track

| Anchor | What it is | Used by |
|---|---|---|
| **Sound** | The track's instrument: the first instrument or Instrument Rack (on audio tracks: the first Audio Effect Rack) | **Faders** (D2) |
| **Focus** | The selected device (Live's blue hand: VST, effect, rack). Selecting a track lands on the device last selected there, usually the instrument | **Knobs** (D1) |

The SMK never moves the selection in Session or Arrangement.

## Controls

| Control | Message (preset Live v3) | Does | Status |
|---|---|---|---|
| Keys, pitch, mod, pedal | ch 1 notes, PB, CC 1, CC 64 | → the armed track | works |
| **K1–K8** (knob bank 1) | CC 30–37, ch 1, relative | **Focus page 1**: rack Macros 1–8 · plug-in Configured 1–8 · Live device bank 1 | script v0.3 |
| **K9–K16** (knob bank 2) | CC 38–45, ch 1, relative | **Focus page 2**: Macros 9–16 · Configured 9–16 · bank 2 | script v0.3 |
| **F1–F4** (fader bank 1) | CC 68–71, ch 1 | **Sound Macros 1–4** | works on Pigments (MIDI config); script v0.3 for racks |
| **F5–F8** (fader bank 2) | CC 72–75, ch 1 | **Sound Macros 5–8** = amp envelope by convention | works on Pigments (MIDI config); script v0.3 for racks |
| ◀ ▶ | CC 56 / 57, ch 1 | previous / next preset inside the plug-in (D5). The script never takes them | works on Pigments |
| Pad bank 1 | notes 36–51, ch 2, Drum Rack order | → the track | works |
| Pad bank 2 | factory notes (ch 10 40–43, ch 2 111–122) | **action pads** (D3), see below | script v0.3 |

Knobs are relative, so they never jump. Knobs on a rack show Macros 1–8 even when the faders hold the same macros (simple, like the SMC's Device mode; can be revisited).

## Faders: script or pass-through

The script takes a fader's CC only when the Sound has a target for it. Otherwise the CC passes through to the track (D7), where a plug-in's own MIDI config can use it.

| Sound on the track | F1–F4 | F5–F8 |
|---|---|---|
| Pigments in the rack template | rack Macros 1–4 (→ Pigments Macro 1–4) | rack Macros 5–8 (→ Amp Attack, Decay, Sustain, Release) |
| bare Pigments | pass through → Pigments MIDI config: Macro 1–4 | pass through → Amp Attack, Decay, Sustain, Release |
| Instrument Rack with mapped macros (15 ARP/KEYS, 17 SAMPLER, 5 DRUMS) | Macros 1–4 | Macros 5–8 |
| Native synth without rack (Meld, Drift), Drum Rack without macros | pass through (nothing) | pass through (nothing) |
| Audio track | first Audio Effect Rack's Macros 1–4 | Macros 5–8 |

**Same meaning on both paths:** the Pigments rack template's Macros 1–8 = Pigments Macro 1–4, Amp Attack, Decay, Sustain, Release, the same order as the Pigments MIDI config. Script path: value scaling (catch-up) and automation. Pigments path: Pigments' "Fader Mode: Scale".

## Pad bank 2: action pads (D3, may change)

| Pads 1–8 (the device) | focus ◀ · focus ▶ (previous / next device on this track) · knob page ◀ · knob page ▶ · device on/off · Macro Variation ◀ · ▶ · randomize macros |
|---|---|
| **Pads 9–16 (capture)** | Capture MIDI · Undo · Redo · Quantize 1/16 · Session Record · Metronome · Tap tempo · (free) |

The script takes exactly pad bank 2's notes: ch 10 notes 40–43 (plus the extra ch 2 notes 16–19 that pads 1–4 send) and ch 2 notes 111–122. Drum notes (ch 2, 36–51) are never touched.

## MIDI Suite changes (D4: only where the factory map is really off)

| # | Control | Factory | Live v3 | Why |
|---|---|---|---|---|
| M1 | Fader bank 2 (F5–F8) | CC 64–67 (pedal CCs, 64 = sustain) | CC 72–75 | sustain on a fader holds notes |
| M2 | Knob bank 2 (K9–K16) | ch 6 CC 48–53 absolute, CC 38, CC 37 (= K8) | CC 38–45, ch 1, relative | the last knob duplicated K8 |
| M3 | Pad bank 1 | GM notes, scattered on a Drum Rack | 36–51 in Drum Rack order | pads hit the wrong Drum Rack pads |
| — | Bank order | the factory's main set sat in bank 2 | main set in bank 1 | K1–K8, Macros and drum pads come first |

Unchanged: keys, strips, ◀ ▶, pad colours (they moved with their pads).

## History
- 6 Dec: proposal (Q1–Q4, M1–M4).
- 7 Dec: Q1 simple, Q2 nothing, Q3/Q4 action pads, M1–M3 accepted, M4 not needed; bank 1 = main set after test round 1.
