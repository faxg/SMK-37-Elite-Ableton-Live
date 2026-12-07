# Concept: the SMK-37 Elite as a track instrument

**Goal:** arm a track (the SMC-Mixer auto-arms the selected one) and play. The SMK's knobs, faders and pads then shape **that track's sound**, with no setup per track and no navigation buttons.

What each control does: [CONTROL_MODEL.md](CONTROL_MODEL.md). What has to match: [SETUP.md](SETUP.md). Where we are: [PLAN.md](PLAN.md).

![Layout](layout.png)

## Principles

1. **No navigation.** The SMK never selects tracks, scenes or views. The SMC-Mixer (and the mouse) decide *what* is selected; the SMK *plays and shapes* it.
2. **Follow the selected track.** With the SMC's Push-style auto-arm, selected = armed = what the keys play.
3. **Notes are sacred.** Keys, drum pads, strips and the pedal always reach the track.
4. **Two anchors.** Faders hold the track's **Sound** (instrument macros); knobs follow the **selected device** (what you clicked or opened).
5. **The plug-in keeps what only it can do.** Preset browsing (◀ ▶) and a bare Pigments' faders go through the plug-in's own MIDI config; the script stays out of the way.
6. **Same position = same meaning on every track.** A few macro conventions (below) make F1–F4 the performance macros and F5–F8 the amp envelope everywhere.
7. **Factory first.** Keep the keyboard's factory setup; change it only where it is really off.

## Roles in the rig

| Device | Job |
|---|---|
| **SMC-Mixer** ([SMC_Mixer_Ring](https://github.com/faxg/SMC-Mixer-Ableton-Live)) | navigate, select + auto-arm, mix the 8-track box, sends/pan, Device mode on the blue-hand device, transport |
| **SMK-37 Elite** (this repo) | play the selected track; Sound macros on the faders, the selected device on the knobs, presets on ◀ ▶, capture / device actions on pad bank 2 |
| **FM-1** | audio instrument, recorded via the Scarlett into existing audio tracks |

## Conventions (Default Set, User Library)

The script maps *positions*; the meaning comes from these conventions. Everything still works without them, just less consistently.

### Instrument racks: Macros 1–16

| Macros | Played with | Convention |
|---|---|---|
| 1–4 | F1–F4 (fader bank 1) | performance: what you ride while playing (e.g. cutoff, resonance, character, space). Pigments: its Macro 1–4 |
| 5–8 | F5–F8 (fader bank 2) | amp envelope: Attack, Decay, Sustain, Release |
| 1–8 / 9–16 | K1–K8 / K9–K16 when the rack is selected | page 2 (9–16) = what you set once (detune, osc mix, noise, glide, chorus, delay, reverb, output) |

**Pigments rack template:** Instrument Rack with Pigments inside; Pigments' Macro 1–4 and Amp Attack, Decay, Sustain, Release Configured in Live and mapped to rack Macros 1–8; Macros 9–16 free. Same order as the Pigments MIDI config, so a bare Pigments and the template feel the same.

**Drum racks** (Instrument Rack around a kit): Macros 1–4 = kit tune, kit decay, tone, drive; 5–8 = glue, punch, room, width.

**Native instruments without a rack** (Meld, Drift, Simpler …): the knobs use Live's own parameter banks; the faders pass through (nothing), unless the instrument is put in a rack.

### Sampler / slicing
Put the sample in **Simpler, Slice mode**: pad bank 1 plays slices 1–16 (slices start at C1 = 36, in Drum Rack order).

## Onboard features worth using

| Button | Use with Live |
|---|---|
| **OCT − / +** | essential on 37 keys (shifts the keys only, not the pads). Modes persist between sessions: check the display if keys sound odd |
| **SCALE** | noodle without wrong notes. Set the same root/scale as the song |
| **CHORD** | one-finger chords |
| **ARP / NOTE REPEAT** | quick ideas on the keyboard's own tempo; for anything you keep, prefer Live's Arpeggiator |
| **GLOBE** | keyboard settings (velocity curves, pad aftertouch, pedal mode). Channels come from the MIDI Suite preset |
| **PATCH / PARA / FX / SEQ** | the internal DX7 synth and sequencer; not needed with Live |
| **BT** | off while on USB, so notes never arrive twice |

## The noodle workflow

1. **SMC:** select the track → it is auto-armed.
2. **SMK:** play. Faders shape the sound (fader bank 1 macros, bank 2 envelope); ◀ ▶ try other presets.
3. Click or open a device → the knobs follow it (script v0.3).
4. Liked it? Pad bank 2: Capture MIDI, Quantize, Undo (script v0.3).
5. To keep moves: Automation Arm + Rec on the SMC, then play and ride.
