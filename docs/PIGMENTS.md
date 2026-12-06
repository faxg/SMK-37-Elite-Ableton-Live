# Pigments 7 and the SMK-37

Pigments can be controlled in two independent ways. Both reach the same Macro 1–4, so we must use one, not both.

| | A: Live "Configure" (remote script) | B: Pigments' own MIDI Learn |
|---|---|---|
| How | Pigments' parameters are added to Live's Configured list; the script moves them | Pigments listens to the CCs arriving on the track (a MIDI config in Pigments) |
| Setup | once per Pigments instance (save the instance as a preset / in the Default Set) | once per computer (Pigments' MIDI config applies to every instance) |
| Works with SMC Device mode, automation lanes, status bar feedback, catch-up | yes | no (automation is recorded as MIDI CC in clips; jumps) |
| Works without the script | no | yes |

## Current state (6 Dec 2026)

- **13 CHORDS and 14 MELODY: no Configured parameters** (Live only sees "Device On"). So today the script (and the SMC's Device mode) can't reach anything in Pigments.
- Pigments' active MIDI config is **"Generic"** ([`presets/pigments7-Generic.pgtmidi`](presets/pigments7-Generic.pgtmidi)), on channel 1:

| CC | 7 | 16 | 17 | 18 | 19 | 71 | 72 | 73 | 74 | 75 | 76 | 77 | 79 | 80–83 | 85 | 91 | 93 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Pigments param id | 0 | 3 | 4 | 1 | 2 | 166 | 8 | 5 | 165 | 6 | 183 | 184 | 7 | 13–16 | 179 | 283 | 205 |

  Param ids aren't documented. Probably: 0 = volume (CC 7), 1–4 = Macro 1–4 (CC 16–19), 5–8 = amp envelope (CC 72/73/75/79 are the standard release/attack/decay/sustain CCs), 165/166 = filter cutoff/resonance (CC 74/71). To check in Pigments' MIDI panel.
- **What the SMK does in Pigments today, without the script:** of all its factory CCs only **F4 (CC 71)** is in that map (param 166, probably resonance). F5 (CC 64) acts as sustain. Everything else (CC 30–38, 48–53, 65–70) is ignored. That's why the knobs and faders felt unmapped.
- Once the script takes the SMK's knob and fader CCs, Pigments no longer receives them, so "Generic" stops interfering. Mod strip (CC 1), pitch bend and the keys still reach Pigments.
