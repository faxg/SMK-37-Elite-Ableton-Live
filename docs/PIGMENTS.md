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
- Pigments' active MIDI config is **"Generic"** ([`presets/Pigments - Generic (factory).pgtmidi`](<presets/Pigments - Generic (factory).pgtmidi>)), on channel 1:

| CC | 7 | 16 | 17 | 18 | 19 | 71 | 72 | 73 | 74 | 75 | 76 | 77 | 79 | 80–83 | 85 | 91 | 93 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Pigments param id | 0 | 3 | 4 | 1 | 2 | 166 | 8 | 5 | 165 | 6 | 183 | 184 | 7 | 13–16 | 179 | 283 | 205 |

  Param ids, confirmed in Pigments' MIDI panel (screenshot, 6 Dec 2026):

| Param id | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 13–16 | 165 | 166 | 179 | 183 | 184 | 283 | 2299 | 2300 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Pigments | Master Volume | Macro 1 | Macro 2 | Macro 3 | Macro 4 | Env Amp Attack | Env Amp Decay | Env Amp Sustain | Env Amp Release | Env 2 A/D/S/R | F1 Cutoff | F1 Resonance | F1 FM Amount | F2 Cutoff | F2 Resonance | FX A2 Dry/Wet | previous preset | next preset |

  Pigments' **Fader Mode = Scale** (MIDI panel) gives absolute faders a catch-up instead of jumps. Keep it.
- **What the SMK does in Pigments today, without the script:** of all its factory CCs only **F4 (CC 71)** is in that map (param 166, probably resonance). F5 (CC 64) acts as sustain. Everything else (CC 30–38, 48–53, 65–70) is ignored. That's why the knobs and faders felt unmapped.
- Once the script takes the SMK's knob and fader CCs, Pigments no longer receives them, so "Generic" stops interfering. Mod strip (CC 1), pitch bend and the keys still reach Pigments.

## Pigments MIDI setup "SMK-37 Elite v3" (7 Dec 2026)

File: [`pigments/Pigments - SMK-37 Elite v3.pgtmidi`](../pigments/Pigments%20-%20SMK-37%20Elite%20v3.pgtmidi). Goes with MIDI Suite preset Live v3 (see [SETUP.md](SETUP.md)). Import it in Pigments' MIDI settings and select it. Built from the user's own "SMK-37 Elite Mapping" ([`presets/`](presets/)), which found the preset ids.

| SMK control | CC (ch 1) | Pigments | Status |
|---|---|---|---|
| ◀ | 56 | param 2299 = previous preset | from the user's mapping |
| ▶ | 57 | param 2300 = next preset | from the user's mapping |
| F1–F4 | 68–71 | param 1–4 = **Macro 1–4** | ids confirmed (screenshot) |
| F5–F8 | 72–75 (preset Live v3, M1) | param 5, 6, 7, 8 = Env Amp Attack, Decay, Sustain, Release | replaces Generic's 72–75 |
| everything else | 7, 76, 77, 80–83, 85, 91, 93 | as "Generic" | the SMK doesn't send these; kept for other controllers |

Removed from Generic (Pigments keeps only one CC per parameter, the last one in the file): CC 71 → F1 Resonance and CC 72–75's old targets (now the faders), **CC 16–19 → Macro 1–4** and **CC 79 → Amp Sustain** (duplicates; CC 79 is why Amp Sustain on CC 74 failed in v2). Not mapped on purpose: the knobs (they send relative steps 1 / 69, which Pigments would read as jumps).

**Rule for the script:** it must never take CC 56 / 57 (preset browsing lives in the plug-in). When the script runs, it takes CC 68–71 for the rack macros, so Pigments' own F1–F4 mapping only acts without the script. Both paths end at the same Macro 1–4.

**Outside Pigments:** the user builds a Pigments rack template with rack Macros 1–4 → Pigments Macro 1–4 (and more macros for the knobs). The script and the SMC's Device mode see the rack macros.
