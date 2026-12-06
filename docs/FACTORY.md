# SMK-37 Elite: factory MIDI messages

What the keyboard sends with its factory settings (Preset 1, never changed in MIDI Suite), as Live receives it on **"SMK-37 Elite Midi"**. Measured with the script's `DEBUG_MIDI` probe in Live 12.4.25b3.

Probe 1: 6 Dec 2026, 20:55–20:58, 2 930 messages. It logged every CC except CC 1 and CC 64, and notes on channel 10 only.

## Confirmed

| Control | Message | Kind | Notes |
|---|---|---|---|
| K1–K8 (knob bank A) | **CC 30–37, ch 1** | relative | only two values: **1** and **69**, one per detent, no acceleration. Direction still to confirm (assumed 1 = right, 69 = left, like the SMC knobs' 1 / 65) |
| F1–F4 (fader bank A) | **CC 68–71, ch 1** | absolute 0–127 | |
| ◀ / ▶ | **CC 56 / CC 57, ch 1** (order to confirm) | momentary 127 on press, 0 on release | |
| OCT − / +, KNOB BANK, FADER BANK, ARP, NOTE REPEAT, SCALE, CHORD, GLOBE … | nothing | internal | As with the SMC's Shift: these can't be used by the script |

## Seen, but odd (to confirm)

| Control | What the log shows | Reading |
|---|---|---|
| K9–K16 (knob bank B) | **CC 48–53 on ch 6, absolute** (the knob counts 0–127 internally, steps of 1, or 6 when turned fast), then **CC 38 and CC 37 on ch 1, relative** | Bank B looks like a mixed factory map: K9–K14 = ch 6 CC 48–53 (absolute), K15 = CC 38, **K16 = CC 37 = the same as K8**. To confirm by turning K9–K16 one by one |
| F5–F8 (fader bank B) | **CC 65, 66, 67, ch 1**, absolute; only three faders showed up | Most likely **F5 = CC 64 = sustain**: the probe hid CC 64 on purpose, so F5 was invisible. CC 65–67 are also "pedal" CCs (portamento, sostenuto, soft) that some synths react to. If confirmed, F5–F8 should be moved in MIDI Suite (D4's "only where something is really off") |

## Not seen yet

| Control | Why |
|---|---|
| Pads (both banks) | No notes arrived on channel 10. Either the pads weren't hit, or they send on another channel (then they played the track as usual and the probe didn't see them). This also explains nothing yet about the "sometimes wrong Drum Rack pad" problem |
| Keys, mod strip, pitch strip, pedal | Not captured on purpose (probe 1 leaves the keys and CC 1 / CC 64 alone) |
| Pad aftertouch, key velocity curve | Probe 2 |

## Probe 2 (next)

`DEBUG_MIDI = 2` logs **everything** (all notes, all CCs including 1 and 64, pitch bend, all channels). The SMK is silent in Live while it runs. Steps, slowly and one control at a time, ideally with a second of pause in between:

1. Fader bank B: F5, F6, F7, F8 each from bottom to top.
2. Knob bank B: K9 … K16, each a few clicks **right only**.
3. Knob bank A: K1 a few clicks **right only** (direction check).
4. ◀ then ▶.
5. Pads bank A: pad 1 … 16 in order. Pads bank B: pad 1 … 16. Then OCT + once, pad 1, OCT − once (back), pad 1.
6. Mod strip, pitch strip, sustain pedal, one key (C3).
7. Quit Live.
