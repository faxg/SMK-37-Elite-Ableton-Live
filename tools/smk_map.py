"""Single source of truth for the SMK-37 Elite setup "Live v3".

Used by tools/smk37_preset.py (MIDI Suite preset), tools/pigments_config.py (Pigments
MIDI config), tools/layout_card.py (docs/layout.svg) and the tests. The remote script
in SMK37_Instrument/ can't import from here (Live loads it on its own); the tests check
that its constants agree once script v0.3 uses this map.

Channels are 1-based here (as MIDI Suite and Pigments show them).
Bank 1 / bank 2 = the keyboard's own bank names. Bank 1 is the main set.
"""

VERSION = 'v3'
PRESET_NAME = 'SMK-37 Elite Live ' + VERSION      # MIDI Suite
PIGMENTS_NAME = 'SMK-37 Elite ' + VERSION         # Pigments MIDI config

KEY_CH = 1
PAD_CH = 2
CTRL_CH = 1

# Knobs: relative, 69 = one click right, 1 = one click left
KNOB_CCS = list(range(30, 46))        # K1-K8 (bank 1) = 30-37, K9-K16 (bank 2) = 38-45
KNOB_RIGHT, KNOB_LEFT = 69, 1

# Faders: absolute 0-127
FADER_CCS = list(range(68, 76))       # F1-F4 (bank 1) = 68-71, F5-F8 (bank 2) = 72-75

# Buttons: 127 on press, 0 on release. Never taken by the script (D5).
PREV_CC, NEXT_CC = 56, 57

# Pad bank 1: Drum Rack order (the keyboard's own second pad table), ch 2
DRUM_PADS = [40, 41, 42, 43, 48, 49, 50, 51,      # pads 1-8 (top row)
             36, 37, 38, 39, 44, 45, 46, 47]      # pads 9-16 (bottom row)

# Pad bank 2: factory notes, left as they are (future action pads, D3)
ACTION_PADS = [(10, n) for n in range(40, 44)] + [(2, n) for n in range(111, 123)]
ACTION_PAD_EXTRA = [(2, n) for n in range(16, 20)]   # extra message of pads 1-4 (mode 5)

# Pigments 7: parameter ids (confirmed in Pigments' MIDI panel, 6 Dec 2026)
PIGMENTS_PARAMS = {
    0: 'Master Volume', 1: 'Macro 1', 2: 'Macro 2', 3: 'Macro 3', 4: 'Macro 4',
    5: 'Env Amp Attack', 6: 'Env Amp Decay', 7: 'Env Amp Sustain', 8: 'Env Amp Release',
    13: 'Env 2 Attack', 14: 'Env 2 Decay', 15: 'Env 2 Sustain', 16: 'Env 2 Release',
    165: 'F1 Cutoff', 166: 'F1 Resonance', 179: 'F1 FM Amount',
    183: 'F2 Cutoff', 184: 'F2 Resonance', 205: 'FX A1 Dry/Wet', 283: 'FX A2 Dry/Wet',
    2299: 'Previous preset', 2300: 'Next preset',
}

# What the SMK controls in Pigments (CC -> param id)
PIGMENTS_SMK = (
    [(PREV_CC, 2299), (NEXT_CC, 2300)]
    + list(zip(FADER_CCS[:4], [1, 2, 3, 4]))        # fader bank 1: Macro 1-4
    + list(zip(FADER_CCS[4:], [5, 6, 7, 8]))        # fader bank 2: amp envelope A D S R
)

# Kept from Pigments' factory "Generic" config (the SMK doesn't send these CCs).
# Generic entries whose CC or parameter the SMK now uses are dropped, because
# Pigments keeps only one CC per parameter (the last one in the file).
PIGMENTS_GENERIC = [
    (7, 0), (16, 3), (17, 4), (18, 1), (19, 2), (71, 166), (72, 8), (73, 5), (74, 165),
    (75, 6), (76, 183), (77, 184), (79, 7), (80, 13), (81, 14), (82, 15), (83, 16),
    (85, 179), (91, 283), (93, 205),
]
