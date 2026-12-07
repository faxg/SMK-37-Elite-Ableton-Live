"""Read (and edit) an M-VAVE MIDI Suite export (.smk37) of the SMK-37 Elite.

Usage:
  python tools/smk37_preset.py FILE           print the control map of any export
  python tools/smk37_preset.py --build-live   write midi-suite/MIDI Suite - SMK-37 Elite Live v3.smk37
                                              from the factory export and tools/smk_map.py

The file format is undocumented. The offsets below were worked out from the factory
Preset 1 export (18 915 bytes) and checked against what Live received in the probes
(docs/FACTORY.md). Fields we don't understand yet are printed raw.

File order vs. hardware banks: every section lists bank 1 first, then bank 2
(the keyboard's own bank names; confirmed by the user on 7 Dec 2026).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import smk_map  # noqa: E402

FACTORY_PATH = 'docs/presets/MIDI Suite - factory Preset 1.smk37'
LIVE_PATH = 'midi-suite/MIDI Suite - %s.smk37' % smk_map.PRESET_NAME

BUTTONS = (0x2A, 0x70)            # 70-byte records: type, ch, cc, min, max, len, sysex...
KNOBS = (0xB6, 6, 16)             # mode, type, ch, cc, min, max
PADS = (0x116, 0x4A, 32)          # mode, ch, note, min, max, colour/extra...
FADERS = (0xA57, 5, 8)            # ch, cc, min, max, flag
ALT_PAD_NOTES = (0xA83, 0x42, 16)  # a second 16-note pad table (purpose unknown)

KNOB_MODES = {0: 'absolute', 3: 'relative'}


def hexs(data):
    return ' '.join('%02X' % b for b in data)


def bank_label(index, per_bank):
    """File index -> bank '1'/'2' + number (the file lists bank 1 first)."""
    bank = '1' if index < per_bank else '2'
    return bank, index % per_bank + 1


def read(path):
    d = open(path, 'rb').read()
    out = {'size': len(d), 'buttons': [], 'knobs': [], 'pads': [], 'faders': [], 'alt_pads': []}
    for name, off in zip(('<', '>'), BUTTONS):
        typ, ch, cc, lo, hi, n = d[off:off + 6]
        out['buttons'].append(dict(name=name, type=typ, ch=ch + 1, cc=cc, min=lo, max=hi,
                                   extra=hexs(d[off + 6:off + 6 + n])))
    start, size, count = KNOBS
    for i in range(count):
        mode, typ, ch, cc, lo, hi = d[start + i * size:start + (i + 1) * size]
        bank, n = bank_label(i, 8)
        out['knobs'].append(dict(bank=bank, n=n, mode=KNOB_MODES.get(mode, 'mode %d' % mode),
                                 type=typ, ch=ch + 1, cc=cc, min=lo, max=hi))
    start, size, count = PADS
    for i in range(count):
        rec = d[start + i * size:start + (i + 1) * size]
        bank, n = bank_label(i, 16)
        out['pads'].append(dict(bank=bank, n=n, mode=rec[0], ch=rec[1] + 1, note=rec[2],
                                min=rec[3], max=rec[4], extra=hexs(rec[5:5 + len(rec[5:].rstrip(b'\x00'))])))
    start, size, count = FADERS
    for i in range(count):
        ch, cc, lo, hi, flag = d[start + i * size:start + (i + 1) * size]
        bank, n = bank_label(i, 4)
        out['faders'].append(dict(bank=bank, n=n, ch=ch + 1, cc=cc, min=lo, max=hi, flag=flag))
    start, step, count = ALT_PAD_NOTES
    out['alt_pads'] = [d[start + i * step] for i in range(count)]
    return out


# ---- editing -----------------------------------------------------------------
# Only fields whose meaning is confirmed are written. Everything else (colours,
# LED messages, unknown bytes) is copied unchanged from the input file.
#
# Bank 1 / bank 2 = the keyboard's own names (KNOB BANK / FADER BANK / pad bank).
# Bank 1 is the FIRST half of every section in the file (confirmed by the user on
# 7 Dec 2026: fader bank 1 = file faders 1-4). During the probes the keyboard
# happened to be in bank 2.

def set_knob(d, file_index, ch, cc, relative=True):
    off = KNOBS[0] + file_index * KNOBS[1]
    d[off:off + 6] = bytes([3, 2, ch - 1, cc, 1, 0x45] if relative else [0, 2, ch - 1, cc, 0, 0x7F])


def set_fader(d, file_index, ch, cc):
    off = FADERS[0] + file_index * FADERS[1]
    d[off] = ch - 1
    d[off + 1] = cc


def pad_record(d, file_index):
    off = PADS[0] + file_index * PADS[1]
    return off, bytes(d[off:off + PADS[1]])


def build_live(src=FACTORY_PATH, dst=LIVE_PATH):
    factory = open(src, 'rb').read()
    d = bytearray(factory)
    # Knobs: bank 1 = K1-K8, bank 2 = K9-K16, all relative like the factory K1-K8 (M2)
    for i, cc in enumerate(smk_map.KNOB_CCS):
        set_knob(d, i, smk_map.CTRL_CH, cc)
    # Faders: bank 1 = F1-F4 (Macros), bank 2 = F5-F8 (M1, away from the pedal CCs 64-67)
    for i, cc in enumerate(smk_map.FADER_CCS):
        set_fader(d, i, smk_map.CTRL_CH, cc)
    # Pad bank 1 = drum pads: the factory GM pad records (file 17-32) with Drum Rack notes (M3).
    # Pad bank 2 = the factory bank-1 records (ch 10 40-43, ch 2 111-122), used as action pads.
    for i in range(16):
        _, drum = pad_record(factory, 16 + i)
        _, action = pad_record(factory, i)
        drum = bytearray(drum)
        drum[1], drum[2] = smk_map.PAD_CH - 1, smk_map.DRUM_PADS[i]
        off1, _ = pad_record(d, i)
        off2, _ = pad_record(d, 16 + i)
        d[off1:off1 + PADS[1]] = drum
        d[off2:off2 + PADS[1]] = action
    os.makedirs(os.path.dirname(dst) or '.', exist_ok=True)
    open(dst, 'wb').write(bytes(d))
    check_live(dst)
    changed = sum(1 for a, b in zip(factory, d) if a != b)
    print('wrote %s (%d bytes, %d bytes changed, matches tools/smk_map.py)' % (dst, len(d), changed))


def check_live(path):
    """Raise if a preset file doesn't send what tools/smk_map.py says."""
    p = read(path)
    m = smk_map
    knobs = [(k['ch'], k['cc'], k['mode']) for k in p['knobs']]
    assert knobs == [(m.CTRL_CH, cc, 'relative') for cc in m.KNOB_CCS], knobs
    assert [(f['ch'], f['cc']) for f in p['faders']] == [(m.CTRL_CH, cc) for cc in m.FADER_CCS]
    assert [(b['ch'], b['cc']) for b in p['buttons']] == [(m.CTRL_CH, m.PREV_CC), (m.CTRL_CH, m.NEXT_CC)]
    pads = [(q['ch'], q['note']) for q in p['pads']]
    assert pads[:16] == [(m.PAD_CH, n) for n in m.DRUM_PADS], pads[:16]
    assert pads[16:] == m.ACTION_PADS, pads[16:]


def main(path):
    p = read(path)
    print('# %s (%d bytes)\n' % (path, p['size']))
    print('| Control | Channel | Message | Mode / range | Raw extra |\n|---|---|---|---|---|')
    for b in p['buttons']:
        print('| %s | %d | CC %d | %d-%d | %s |' % (b['name'], b['ch'], b['cc'], b['min'], b['max'], b['extra']))
    for k in sorted(p['knobs'], key=lambda k: (k['bank'], k['n'])):
        label = 'K%d' % (k['n'] if k['bank'] == '1' else k['n'] + 8)
        print('| %s (bank %s) | %d | CC %d | %s %d-%d | |' % (label, k['bank'], k['ch'], k['cc'],
                                                            k['mode'], k['min'], k['max']))
    for f in sorted(p['faders'], key=lambda f: (f['bank'], f['n'])):
        label = 'F%d' % (f['n'] if f['bank'] == '1' else f['n'] + 4)
        print('| %s (bank %s) | %d | CC %d | %d-%d | |' % (label, f['bank'], f['ch'], f['cc'], f['min'], f['max']))
    for pad in sorted(p['pads'], key=lambda q: (q['bank'], q['n'])):
        print('| Pad %d (bank %s) | %d | note %d | mode %d | %s |' % (pad['n'], pad['bank'], pad['ch'], pad['note'],
                                                            pad['mode'], pad['extra']))
    print('\nSecond pad note table (purpose unknown): %s' % ', '.join(str(n) for n in p['alt_pads']))


if __name__ == '__main__':
    if sys.argv[1] == '--build-live':
        build_live(*sys.argv[2:4])
    else:
        main(sys.argv[1])
