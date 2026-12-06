# SMK-37 Elite: factory MIDI messages

What the keyboard sends with its factory settings (Preset 1, never changed in MIDI Suite), as Live receives it on **"SMK-37 Elite Midi"**. Measured with the script's `DEBUG_MIDI` probe in Live 12.4.25b3.

- Probe 1 (6 Dec 2026, 20:55): every CC except CC 1 / CC 64, notes on channel 10 only. 2 930 messages.
- Probe 2 (6 Dec 2026, 21:06): everything (`DEBUG_MIDI = 2`), one control at a time. 1 222 messages.

## Confirmed

| Control | Message | Kind | Notes |
|---|---|---|---|
| Keys | notes, **ch 1** | velocity | OCT − / + shift the keys only, not the pads |
| Pitch strip | pitch bend, ch 1 | springs back to centre | |
| Mod strip | **CC 1**, ch 1 | absolute | |
| K1–K8 (knob bank A) | **CC 30–37, ch 1** | relative, one message per click: **69 = right, 1 = left** | no acceleration |
| F1–F4 (fader bank A) | **CC 68–71, ch 1** | absolute 0–127 | |
| ◀ | **CC 56, ch 1** | 127 on press, 0 on release | |
| ▶ | **CC 57, ch 1** | 127 on press, 0 on release | |
| Pads, bank A (default) | notes, **ch 2** (not 10 as the manual says) | velocity, note off on release | **GM drum layout**, see below. Same notes after OCT − / + |
| Pads, bank B | notes, ch 2, **chromatic from 111 up** (111–122 seen) | velocity | far above any Drum Rack's pads |
| OCT − / +, KNOB BANK, FADER BANK, ARP, NOTE REPEAT, SCALE, CHORD, GLOBE … | nothing | internal | can't be used by the script (like the SMC's Shift) |

### Pad bank A: factory notes

In the order pad 1 … 16 was hit (pad numbering as printed on the keyboard; the physical rows are still to be confirmed):

| Pad | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Note | 40 | 38 | 46 | 44 | 49 | 55 | 51 | 53 | 37 | 36 | 42 | 54 | 48 | 47 | 45 | 43 |
| GM sound | E-snare | snare | open hat | pedal hat | crash | splash | ride | ride bell | side stick | kick | closed hat | tamb. | hi tom | mid tom | low tom | floor tom |

**This explains "pads sometimes off on a Drum Rack":** a Drum Rack shows notes 36–51 as a chromatic 4 × 4 grid. The factory pads send a GM kit layout instead: kick, snare and hats land on the right sounds in GM-style kits, but the pads are scattered over the grid, and pads 6, 8 and 12 (notes 55, 53, 54) fall outside the 16 visible Drum Rack pads.

## Still open (probe 3)

| Control | What we know | Needed |
|---|---|---|
| K9–K16 (knob bank B) | Probe 1 suggested **ch 6 CC 48–53 (absolute)** plus CC 38 and CC 37 (ch 1, relative). Probe 2 saw nothing from bank B (bank probably not switched) | turn each K9 … K16 a few clicks right, one by one, after pressing KNOB BANK |
| F5–F8 (fader bank B) | Probe 1 saw CC 65, 66, 67 (ch 1); probe 2 saw only F1–F4 again | move each F5 … F8, one by one, after pressing FADER BANK. Suspicion: F5 = CC 64 = sustain |
| Pad bank B, pads 13–16 | 111–122 seen | presumably 123–126 |
| Sustain pedal | no CC 64 in probe 2 (pedal not connected?) | only if a pedal is used |
| Physical pad rows | | which pads are the top row |

Side note from probe 2: one key produced a repeating Cm7 chord at notes 108–118 every 0.5 s, i.e. OCT + several times, CHORD and NOTE REPEAT were on. Onboard modes stay active between sessions, so check the display if keys sound strange.
