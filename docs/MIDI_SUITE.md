# MIDI Suite preset for SMK37_Instrument

Set these in M-VAVE **MIDI Suite** and save them to a preset slot (GLOBE → K1 picks the preset on the keyboard). The numbers are the defaults at the top of `SMK37_Instrument/SMK37Instrument.py`; if MIDI Suite can't do something (for example a channel per control), use what it allows and change the constants in the script instead.

Why these numbers: they are "undefined" CCs, so even if one leaked to a track it would not modulate anything. Channel 16 keeps them away from the keys (ch 1), the pads (ch 10) and the SMC-Mixer (ch 1 CC 16–23).

| Control | Message | Script constant |
|---|---|---|
| K1–K8 (knob bank A) | CC 102–109, **ch 16** | `KNOB_CCS`, `CTRL_CH = 15` |
| K9–K16 (knob bank B) | CC 110–117, ch 16 | `KNOB_CCS` |
| Knob type | relative if offered (note which kind), else absolute 0–127 | `KNOB_MODE` |
| F1–F4 (fader bank A) | CC 20–23, ch 16 | `FADER_CCS` |
| F5–F8 (fader bank B) | CC 24–27, ch 16 | `FADER_CCS` |
| ◀ / ▶ | CC 28 / 29, ch 16, 127 on press (momentary) | `LEFT_CC`, `RIGHT_CC` |
| Pads bank A | notes 36–51, ch 10 | (not used by the script) |
| Pads bank B | notes 52–67, ch 10 | `ACTION_PAD_NOTES`, `PAD_CH = 9` |
| Keys | ch 1 | (not used by the script) |
| Mod strip | CC 1 · Pitch strip: pitch bend · Pedal: CC 64 | (not used by the script) |

Relative encodings the script understands:

| MIDI Suite / manual says | `KNOB_MODE` |
|---|---|
| 1 = right, 127 = left ("two's complement") | `relative_twos` |
| 65 = right, 63 = left ("binary offset", 64 = centre) | `relative_offset` |
| 1 = right, 65 = left ("signed bit", like the SMC knobs) | `relative_signed` |

Keyboard settings (GLOBE): key channel 1, pad channel 10, pad aftertouch on, pedal = Sustain. Bluetooth off while on USB.
