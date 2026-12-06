# Concept: the SMK-37 Elite as a track instrument

**Goal:** arm a track (the SMC-Mixer auto-arms the selected one) and start noodling at once. Every knob, fader and pad on the SMK then shapes **that track's sound**, whatever instrument it holds, without any setup per track and without a single navigation button.

![Layout](layout.png)

## 1. Principles

1. **No navigation.** The SMK never selects tracks, scenes, devices or views. The SMC-Mixer (and the mouse) decide *what* is selected; the SMK *plays and shapes* it.
2. **Follow the selected track.** With the SMC's Push-style auto-arm, selected = armed = what you hear from the keys.
3. **Notes are sacred.** Keys, pad bank A, pitch and mod strips, aftertouch and the sustain pedal go straight to the track. The script only takes the CCs of the knobs, faders and ◀ ▶, plus (optionally) pad bank B.
4. **Lock to the instrument, not the blue hand.** The knobs find the track's instrument themselves (also inside racks). The SMC's Device mode keeps following the blue hand, so the two controllers complement each other: SMK = the sound source, SMC = the effect you clicked.
5. **Same position = same meaning on every track.** A small macro convention (section 5) makes K1 "brightness" everywhere, F1–F4 always an envelope, F5–F8 always FX.
6. **Keep the keyboard's own tricks.** Octave, Scale, Chord, Arp and Note Repeat transform notes before Live and need no script.

## 2. What the SMK-37 Elite has, and who owns it

| Control | Count | Sends | Owner |
|---|---|---|---|
| Keys | 37, velocity | notes, ch 1 (GLOBE → K2) | **track** |
| Pitch / Mod strips | 2 touch strips | pitch bend / CC 1 | **track** |
| Sustain jack | 1 | CC 64 (or expression) | **track** |
| Pads | 16 RGB, velocity + aftertouch, 2 banks (KNOB BANK + FADER BANK together) | notes, ch 10 (GLOBE → K3) | bank A **track**, bank B **script** |
| Knobs | 8 endless encoders, 2 banks (KNOB BANK) = 16 | CC / aftertouch / pitch, set in MIDI Suite | **script** |
| Faders | 4, 2 banks (FADER BANK) = 8 | CC, set in MIDI Suite | **script** |
| ◀ ▶ | 2 | custom MIDI (MIDI Suite) | **script** |
| OCT − / OCT + | 2 | internal transpose | keyboard |
| ARP, NOTE REPEAT, SCALE, CHORD | 4 | internal note engine | keyboard |
| GLOBE, BT, PATCH, PARA, FX, SEQ, SEQ PLAY, SEQ REC | 8 | settings, internal DX7 synth, internal sequencer | keyboard |
| Display 1.54" | 1 | not writable by Live | keyboard |
| Back: USB-C, 3.5 mm MIDI out, audio out, sustain | | | |

The bank buttons switch the hardware between two sets of CC numbers. That maps naturally onto pages: **knob bank B = sound page 2, fader bank B = FX**.

## 3. Roles in the rig

| Device | Job |
|---|---|
| **SMC-Mixer** (SMC_Mixer_Ring) | navigate, select + auto-arm, mix the 8-track box, sends/pan on the selected track, Device mode on the blue-hand device, transport |
| **SMK-37 Elite** (SMK37_Instrument) | play the selected track; shape its instrument (knobs), envelope (F1–F4), FX (F5–F8); capture / undo / sound snapshots (pad bank B, ◀ ▶) |
| **FM-1** | audio instrument, recorded via the Scarlett into existing audio tracks |

## 4. The layout

| Control | Function on the selected track |
|---|---|
| **K1–K8** (knob bank A) | **Sound page 1:** rack Macros 1–8 · plug-in Configured 1–8, skipping Macro 1–4 (they are on the faders) · Live device: best-of bank |
| **K9–K16** (knob bank B) | **Sound page 2:** Macros 9–16 · Configured 9–16 · Live device: bank 2 |
| **F1–F4** (fader bank A) | **Macros 1–4:** Pigments' Macro 1–4 (also inside a rack) or a rack's Macros 1–4 when they are mapped. Without macros: the selected Drum Rack pad's Volume, Tune, Decay, Tone, or the synth's Attack, Decay, Sustain, Release |
| **F5–F8** (fader bank B) | **FX:** Macros 1–4 of the first Audio Effect Rack after the instrument (the "SMK FX" rack); otherwise Dry/Wet of the first four effects; otherwise Sends A–D |
| **◀ ▶** | Previous / next **Macro Variation** of the instrument rack (sound snapshots) |
| **Pads, bank A** | notes 36–51 → Drum Rack pads 1–16, Simpler slices 1–16, or plain notes |
| **Pads, bank B** (action pads) | 1 Capture MIDI · 2 Session Record · 3 Undo · 4 Redo · 5 Quantize clip (1/16) · 6 Randomize macros · 7 Store variation · 8 Metronome · 9–16 recall Macro Variation 1–8 |
| Keys, strips, pedal, Octave, Scale, Chord, Arp, Note Repeat | untouched: straight to the track / onboard |

Feedback: Live's status bar shows `SMK: 13 CHORDS > Pigments | F1-4 envelope | F5-8 Sends` on every track change, and `SMK K3 Env Amt: 42 %` while you turn. Absolute controls never jump: they catch up smoothly (value scaling, the same feel as the SMC faders). Every move writes automation when Automation Arm + Rec are on.

## 5. Conventions that make it feel the same everywhere

The script is generic: it maps *positions*. The meaning comes from a few conventions in the racks and presets. They pay off over years, because muscle memory then works on every track and every new project.

### Synth macros (Instrument Racks, and Pigments' Configured order)

| Page 1 "play" | K1 | K2 | K3 | K4 | K5 | K6 | K7 | K8 |
|---|---|---|---|---|---|---|---|---|
| | Cutoff | Resonance | Filter env amount | Drive | Timbre (wavetable pos, shape) | Mod depth (LFO amount) | Mod rate | Space (FX wet) |
| **Page 2 "design"** | **K9** | **K10** | **K11** | **K12** | **K13** | **K14** | **K15** | **K16** |
| | Detune / unison | Osc mix / sub | Noise | Glide | Chorus / width | Delay | Reverb | Output |

Rules of thumb: page 1 = what you ride while playing, page 2 = what you set once. Fewer than 16 macros is fine; empty positions just do nothing. Unused rack macros stay hidden (Live's macro count), the script skips hidden ones.

**Pigments:** configure Macro 1–4 (they go to F1–F4, Pigments' four big performance macros), then up to 16 more parameters in this order for the knobs. Save it as the default Pigments preset so every new instance starts mapped.

**Native Live instruments without a rack** (Meld, Drift, Wavetable, Operator, Simpler, Sampler): nothing to do. The knobs use Live's own curated best-of bank (the one Push shows first) and bank 2; F1–F4 find the amp envelope by name.

### Drum Rack macros (the Instrument Rack around a kit)

| K1 | K2 | K3 | K4 | K5 | K6 | K7 | K8 |
|---|---|---|---|---|---|---|---|
| Kit tune | Kit decay | Tone / filter | Drive | Glue comp | Transient / punch | Room | Width |
| **K9** Kick level | **K10** Snare/clap level | **K11** Hats level | **K12** Perc level | **K13** Kick tune | **K14** Snare tune | **K15** Hat decay | **K16** Output |

Per-voice tweaks happen on the faders: turn on **Auto Select** in the Drum Rack's pad view, hit a pad, and F1–F4 become that pad's Volume, Tune, Decay and Tone.

### Sampler / slicing

Put the sample in **Simpler, Slice mode**: pads bank A play slices 1–16 straight away (slices start at C1 = note 36). In a rack (like 17 SAMPLER's Granular Slicing rack) the macros take over the knobs; F1–F4 still reach the Simpler's envelope inside.

### "SMK FX" Audio Effect Rack (F5–F8)

One small rack, saved in the User Library and dropped right after the instrument on each instrument track:

| F5 | F6 | F7 | F8 |
|---|---|---|---|
| Filter sweep (Auto Filter HP or DJ-style) | Echo throw (Echo dry/wet + feedback) | Reverb (Hybrid Reverb or Reverb wet) | Drive / crush (Roar or Redux) |

All four default to "off" at 0 so a fader at the bottom is always neutral. Tracks without the rack still get something useful: the effects' Dry/Wet, or the sends.

### Macro Variations as sound snapshots

Store a few variations per rack (pad 7, or Live's variation panel): clean, wide, dirty, ambient. ◀ ▶ step through them while playing; pads 9–16 jump straight to one. Pad 6 randomizes the macros for happy accidents, pad 3 undoes it.

## 6. Onboard features worth using

| Button | Use with Live |
|---|---|
| **OCT − / +** | essential on 37 keys; both together = back to 0 |
| **SCALE** | noodle without wrong notes (off-scale keys snap to the scale). Set the same root/scale as the song |
| **CHORD** | one-finger chords for 13 CHORDS and pads |
| **ARP / NOTE REPEAT** | quick ideas. They run on the keyboard's own tempo; for anything you keep, prefer Live's Arpeggiator / Drum Rack repeat (they follow Live's clock). *To test: does the SMK follow MIDI clock if Live sends Sync to it?* |
| **GLOBE** | settings: keys ch 1, pads ch 10, velocity curves, pad aftertouch, pedal mode |
| **PATCH / PARA / FX / SEQ** | the internal DX7 synth and sequencer. Not needed with Live; the audio out stays unplugged |
| **BT** | off while on USB, so notes never arrive twice |

## 7. The noodle workflow

1. **SMC:** ▲ ▼ / ◀ ▶ to the track → it is auto-armed.
2. **SMK:** play. Status bar says what the controls now hold.
3. Shape with K1–K8, envelope on F1–F4, throws on F5–F8. ◀ ▶ for another variation.
4. Liked it? **Pad bank B 1 = Capture MIDI** (Live keeps what you just played, even without recording). **5 = Quantize**, **3 = Undo** if needed.
5. To keep knob moves too: Automation Arm + Rec on the SMC, then play and ride.

## 8. Rollout

*Update after the first hardware test (v0.2): the factory behaviour is often fine already. So the plan is to keep the factory messages wherever they work and only change what doesn't (pad notes for Drum Racks, knob/fader assignments). F1–F4 now go to Pigments Macros 1–4.*

1. **Probe** (lesson from the SMC script): install, set `DEBUG_MIDI = True`, touch every knob (both banks), fader (both banks), ◀ ▶ and pad bank B, quit Live, read `SMK37:` lines in Log.txt. This tells us the factory messages.
2. **MIDI Suite preset** ([MIDI_SUITE.md](MIDI_SUITE.md)): put all knobs/faders/◀ ▶ on channel 16 with the CCs the script expects (or change the numbers at the top of the script to match what MIDI Suite allows).
3. **Remove the old MIDI-map** of the SMK knobs to Pigments macros (Live: MIDI Map mode → delete), otherwise moves arrive twice.
4. **Conventions:** Pigments Configured order + default preset; macros on 15 ARP / KEYS (currently unmapped) and the drum racks; save an "SMK FX" rack.
5. Play a week, then adjust: v0.2 = whatever felt wrong.

### Open questions for the probe

- Can MIDI Suite set the encoders to **relative** mode? Then `KNOB_MODE = 'relative_…'` gives perfect endless knobs; absolute also works (value scaling).
- Can MIDI Suite set a **channel per control group**? If not, keep the default and set `CTRL_CH` to it.
- Which **notes does pad bank B** send (17–32? 52–67?) → `ACTION_PAD_NOTES`.
- Do the **pads accept LED colours** over MIDI? Then v0.2 can colour action pads by state (variation, metronome, session record).
- Do KNOB BANK / FADER BANK send anything themselves? (If yes, the script could announce the page.)
