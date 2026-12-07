# SMK-37 Elite for Ableton Live 12.4 (opinionated)

Use the **M-VAVE SMK-37 Elite** (37 keys, 16 RGB pads, 8 endless knobs × 2 banks, 4 faders × 2 banks) with Ableton Live 12.4 Suite as a **track instrument**: it never navigates Session or Arrangement, it plays and shapes the selected track.

- **Faders** hold the track's sound: fader bank 1 = Macros 1–4, fader bank 2 = Macros 5–8 (on Pigments: Macro 1–4 and the amp envelope).
- **Knobs** follow the selected device: knob bank 1 = page 1, knob bank 2 = page 2 (script v0.3, next).
- **◀ ▶** = previous / next preset inside the plug-in.
- **Pad bank 1** = drum pads in Drum Rack order; **pad bank 2** = action pads (script v0.3).

Designed to sit next to [SMC-Mixer Ring](https://github.com/faxg/SMC-Mixer-Ableton-Live), which navigates and auto-arms.

![SMK-37 Elite layout in Live](docs/layout.png)

## Three parts that must match

| # | Part | File | Status |
|---|---|---|---|
| 1 | **MIDI Suite preset**: what the keyboard sends | [`midi-suite/MIDI Suite - SMK-37 Elite Live v3.smk37`](<midi-suite/MIDI Suite - SMK-37 Elite Live v3.smk37>) | tested 7 Dec 2026 |
| 2 | **Pigments MIDI config**: what Pigments does with it | [`pigments/Pigments - SMK-37 Elite v3.pgtmidi`](<pigments/Pigments - SMK-37 Elite v3.pgtmidi>) | tested 7 Dec 2026 |
| 3 | **Live**: MIDI ports, the remote script, rack templates | [`SMK37_Instrument/`](SMK37_Instrument/) | script v0.2 = placeholder, **v0.3 next** |

Details, rules and the test log: [docs/SETUP.md](docs/SETUP.md).

## Install

1. **MIDI Suite** (M-VAVE): import `MIDI Suite - SMK-37 Elite Live v3.smk37` and send it to the keyboard. Keep your own export of the factory preset as a backup (ours: `docs/presets/`).
2. **Pigments**: MIDI tab → MIDI Config → import `Pigments - SMK-37 Elite v3.pgtmidi`, select "SMK-37 Elite v3", Fader Mode **Scale**. Applies to every Pigments instance.
3. **Live**: Settings → Link, Tempo & MIDI → MIDI Ports: "SMK-37 Elite Midi" In = **Track on** + **Remote on**. Tracks' MIDI From = All Ins / All Channels.
4. **Script** (optional until v0.3): copy `SMK37_Instrument` into the User Library's `Remote Scripts` folder, restart Live, choose **SMK37_Instrument** in a Control Surface slot (Input: SMK-37 Elite, Output: None). v0.2 still uses placeholder MIDI numbers, so it takes nothing yet.

## Docs

| Doc | What |
|---|---|
| [CONCEPT.md](docs/CONCEPT.md) | principles, roles, macro conventions, workflow |
| [CONTROL_MODEL.md](docs/CONTROL_MODEL.md) | what every control does |
| [SETUP.md](docs/SETUP.md) | the three parts, their versions, rules, test log |
| [PLAN.md](docs/PLAN.md) | brief, decisions D1–D9, phases |
| [FACTORY.md](docs/FACTORY.md) | factory MIDI map (baseline) |
| [PIGMENTS.md](docs/PIGMENTS.md) | Pigments: parameter ids, MIDI config vs Live Configure |

## Development

All MIDI numbers live in [`tools/smk_map.py`](tools/smk_map.py). The files for parts 1 and 2 and the layout card are generated from it:

```
python tools/smk37_preset.py --build-live   # MIDI Suite preset (from the factory export)
python tools/pigments_config.py             # Pigments MIDI config
python tools/layout_card.py                 # docs/layout.svg (rsvg-convert docs/layout.svg -o docs/layout.png)
python tools/smk37_preset.py FILE           # print the control map of any MIDI Suite export
python tests/test_tools.py                  # generated files match the map and each other
python tests/test_smk37_instrument.py       # remote script, against a small fake Live API
```

The `.smk37` format is undocumented; `tools/smk37_preset.py` only writes fields whose meaning is confirmed and copies everything else from the factory export.

## Notes
- Unofficial; not affiliated with M-VAVE, Arturia or Ableton. The remote script uses Live's undocumented Python API, which can change between Live versions.
- Developed with Claude (Anthropic) for a home-studio setup.

## License
MIT. See [LICENSE](LICENSE).
