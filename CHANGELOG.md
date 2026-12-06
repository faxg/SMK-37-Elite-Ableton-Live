# Changelog

## Unreleased
- `tools/smk37_preset.py`: decodes MIDI Suite `.smk37` exports. Factory Preset 1 export in `docs/presets/`.
- docs/FACTORY.md now based on the export: K9–K14 ch 6 absolute, K16 = CC 37 (same as K8), F5–F8 = CC 64–67 (F5 = sustain), pads ch 2 (GM layout), pad bank B.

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
