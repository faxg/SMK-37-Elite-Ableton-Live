# Plan

Opinionated tweaking workflow for the SMK-37 Elite in Live 12.4 Suite, worked through phase by phase with the user. Each phase ends with a check in Live.

## Brief (6 Dec 2026)
- The keyboard never navigates Session or Arrangement. It works **inside the selected MIDI or audio track**: instrument, effects, macros, the track itself.
- If a VST is open or a device is selected, knobs, faders and pads control its parameters meaningfully.
- Stay close to generic. Structures in the Default Set are allowed where they clearly pay off.
- Much already works out of the box; this is tweaking, not a rebuild.

## Decisions
| # | Topic | Decision | Date |
|---|---|---|---|
| D1 | Knobs | Follow the **selected device** (blue hand): VST, effect or rack. K1–K8 = page 1, K9–K16 = page 2. | 6 Dec |
| D2 | Faders | Hold the track's **Sound**: F1–F4 = Macros 1–4, F5–F8 = Macros 5–8 (Pigments: Macro 1–4 + amp envelope). | 6–7 Dec |
| D3 | Pad bank 2 | **Action pads** (script) on the factory notes; layout may change later. | 7 Dec |
| D4 | Factory MIDI | Keep the factory setup; change it in MIDI Suite only where it is really off (M1–M3 in [CONTROL_MODEL.md](CONTROL_MODEL.md)). | 6 Dec |
| D5 | ◀ ▶ | Previous / next preset **inside the plug-in**; the script never takes CC 56 / 57. | 6 Dec |
| D6 | Pigments | Two paths to the same parameters: the **Pigments MIDI config** (works without the script) and a **Pigments rack template** (for the script, the SMC and automation). | 6 Dec |
| D7 | Faders without macros | Nothing: they pass through to the track. | 7 Dec |
| D8 | MIDI Suite preset | **Live v3**: bank 1 = main set; M1 fader bank 2 → CC 72–75, M2 knob bank 2 → CC 38–45 relative, M3 pad bank 1 in Drum Rack order. | 7 Dec |
| D9 | Three parts | MIDI Suite preset, Pigments MIDI config and Live are versioned together ([SETUP.md](SETUP.md)); their numbers come from one file, [`tools/smk_map.py`](../tools/smk_map.py). | 7 Dec |

## Phases
| Phase | Goal | Output | Status |
|---|---|---|---|
| 0 Baseline | What works out of the box | [FACTORY.md](FACTORY.md) | **done** (probes 1–2 + MIDI Suite export) |
| 1 Control model | What every control does | [CONTROL_MODEL.md](CONTROL_MODEL.md), layout card | **done** 7 Dec |
| 4 Pads | Drum Rack order | preset Live v3 (M3) | **done** 7 Dec (tested) |
| 3a Pigments | Pigments MIDI config | `pigments/Pigments - SMK-37 Elite v3.pgtmidi` | **done** 7 Dec (tested) |
| 2 Script v0.3 | Knobs on the focus, faders on the Sound with pass-through, action pads; numbers from `tools/smk_map.py`; tests first, then one topic per Live round | script, tests, CHANGELOG | **next** |
| 3b Default Set | Pigments rack template (Macros 1–8 as in CONTROL_MODEL), macro naming for own racks | User Library presets, notes in [CONCEPT.md](CONCEPT.md) | user builds the rack template |
| 5 Polish | Status-bar feedback, layout card, README, v1.0 | release | last |

## Findings
- Live has **no built-in control surface** for the SMK: plain MIDI input ("SMK-37 Elite Midi": Track + Remote; "(Port 2)", "(Port 3)": Remote) plus a USB audio device "SMK-37 Elite Audio".
- The keyboard's OCT, bank, ARP, SCALE, CHORD, GLOBE … buttons send nothing; onboard modes (CHORD, NOTE REPEAT, octave) persist between sessions.
- Pigments keeps **one CC per parameter** (the last one in its config).
