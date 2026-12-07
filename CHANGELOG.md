# Changelog

## Setup v3 (2026-12-07)
Covers the MIDI Suite preset and the Pigments MIDI config; the script is unchanged (v0.2.1).
- **MIDI Suite preset "Live v3"** (`midi-suite/`): bank 1 = main set; fader bank 2 → CC 72–75 (was the pedal CCs 64–67), knob bank 2 → CC 38–45 relative (was ch 6 absolute + a duplicate of K8), pad bank 1 in Drum Rack order (was GM). Tested.
- **Pigments MIDI config "SMK-37 Elite v3"** (`pigments/`): ◀ ▶ = previous / next preset, fader bank 1 = Macro 1–4, fader bank 2 = Amp Attack, Decay, Sustain, Release; one CC per parameter. Tested.
- `tools/smk_map.py`: one source for all MIDI numbers. `tools/smk37_preset.py` (decode + `--build-live`), `tools/pigments_config.py`, `tools/layout_card.py` generate from it; `tests/test_tools.py` checks the generated files.
- Docs: CONTROL_MODEL.md (decided), SETUP.md (three parts, test log), FACTORY.md (factory baseline from the MIDI Suite export), PIGMENTS.md; CONCEPT.md, PLAN.md, README and the layout card updated; MIDI_SUITE.md (v0.1's channel-16 preset) removed.
- Earlier drafts Live v1/v2 and Pigments v1/v2 were never released (v2 had the banks swapped and a duplicate Amp Sustain mapping).

## v0.2.1 (2026-12-06)
- `DEBUG_MIDI = 2`: full probe (all notes, all CCs incl. mod/sustain, pitch bend, all channels).
- docs/FACTORY.md: factory messages from probe 1 (knobs CC 30–37 relative, faders CC 68–71, ◀ ▶ CC 56/57; bank B oddities).

## v0.2 (2026-12-06)
- F1–F4 = Macros 1–4: Pigments' Macro 1–4 (also inside a rack) or a rack's mapped Macros 1–4; falls back to the Drum Rack pad / envelope.
- Plug-in knobs skip Macro 1–4, so K1 is the first other Configured parameter.
- DEBUG_MIDI probe also logs pad notes (to check the Drum Rack order) and leaves the mod strip and pedal alone.

## v0.1 (2026-12-05)
- First version, written from the concept (docs/CONCEPT.md); not yet tested on hardware.
- Follows the selected track; no navigation. Keys, pad bank A, wheels and pedal are never touched.
- K1–K16: the track's instrument (rack Macros 1–16, plug-in Configured 1–16, Live best-of bank + bank 2), independent of the blue hand.
- F1–F4: envelope by name (inside racks too); Drum Rack: selected pad Volume / Tune / Decay / Tone.
- F5–F8: first Audio Effect Rack's Macros 1–4, else Dry/Wet of the first 4 effects, else Sends A–D.
- ◀ ▶: Macro Variations. Pad bank B: Capture MIDI, Session Record, Undo, Redo, Quantize, Randomize, Store variation, Metronome, Variations 1–8.
- Value-scaling catch-up for absolute controls, relative knob modes, automation gestures, status-bar feedback, DEBUG_MIDI probe mode.
