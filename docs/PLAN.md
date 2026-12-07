# Plan

Opinionated tweaking workflow for the SMK-37 Elite in Live 12.4 Suite. Worked through phase by phase with the user; each phase ends with a check in Live.

## Brief (6 Dec 2026)
- The keyboard never navigates Session or Arrangement. It works **inside the selected MIDI or audio track**: instrument, effects, macros, the track itself.
- If a VST is open or a device is selected, knobs, faders and pads control its parameters meaningfully.
- Stay close to generic. Structures in the Default Set are allowed where they clearly pay off.
- Much already works out of the box; this is tweaking, not a rebuild.

## Decisions
| # | Topic | Decision | Date |
|---|---|---|---|
| D1 | Knobs (K1–K16) | Follow the **selected device** (blue hand): VST, effect or rack. Replaces v0.2's "always the instrument". | 6 Dec |
| D2 | Faders | **F1–F4 = Macros 1–4, F5–F8 = Macros 5–8** of the instrument (Pigments: its Macro 1–4; racks: rack macros). Open: what F5–F8 do on Pigments, which has only 4 macros. | 6 Dec |
| D3 | Pad bank B | **Action pads** (script), on the factory notes; layout may change later. | 7 Dec |
| D7 | Faders without macros | Nothing: they pass through to the track. | 7 Dec |
| D8 | MIDI Suite preset "Live v3" | M1 (F5–F8 = CC 72–75 → Pigments amp envelope), M2 (K9–K16 = CC 38–45, relative), M3 (pads A in Drum Rack order). | 7 Dec |
| D9 | Three parts | MIDI Suite preset, Pigments MIDI config and Live (script, ports, rack templates) are versioned together in [SETUP.md](SETUP.md). | 7 Dec |
| D5 | ◀ ▶ | CC 56 / 57 stay on the track: **previous / next preset inside the plug-in** (Pigments via its own MIDI setup). The script never takes them. | 6 Dec |
| D6 | Pigments | Two paths to Macro 1–4: a **Pigments MIDI setup** (`pigments/Pigments - SMK-37 Elite v3.pgtmidi`, works without the script) and a **Pigments rack template** (rack Macros → Pigments, for the script/SMC/automation). | 6 Dec |
| D4 | Factory MIDI | **Keep the factory setup; the script adapts.** MIDI Suite only where something is really off (e.g. pad order). | 6 Dec |

## Phases
| Phase | Goal | Output | Status |
|---|---|---|---|
| 0 Baseline | What works out of the box: factory messages (probe log), pad notes and octave behaviour, how Live sees the SMK | `docs/FACTORY.md` | **done**: probes 1–2 + MIDI Suite export (`tools/smk37_preset.py`) |
| 1 Control model | Settle D1–D3 in detail (knob pages for big VSTs, fader fallbacks, ◀ ▶, pad bank B, feedback) | `docs/CONTROL_MODEL.md` (proposal), then `CONCEPT.md` + layout card | **in progress** |
| 2 Script v0.3 | Built on the factory messages and the control model; tests first, then one topic per Live round | script, tests, CHANGELOG | after 1 |
| 3 Default Set | Only what pays off: Pigments default preset (Macro 1–4 + Configured order), macro naming for own racks, maybe an FX rack | notes in `CONCEPT.md` | after 2 |
| 4 Pads | Drum Rack order (MIDI Suite if needed), pad bank B role | | after 0/1 |
| 5 Polish | Status-bar feedback, layout card, README, v1.0 | release | last |

## Findings so far
- Live has **no built-in control surface** for the SMK. It shows up as a plain MIDI input ("SMK-37 Elite Midi": Track on, Remote on; "(Port 2)" and "(Port 3)": Remote on), plus a USB audio device "SMK-37 Elite Audio". "Out of the box" = notes, pitch bend, mod and pedal reach the armed track; knobs/faders only do something where they are MIDI-mapped or a plug-in listens to their CCs.
- First hardware test (factory settings, no script): often fine; pads sometimes hit the wrong Drum Rack pads; knobs and faders not mapped meaningfully; faders wanted on Pigments Macros 1–4.
