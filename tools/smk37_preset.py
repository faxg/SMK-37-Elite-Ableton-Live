"""Read (and edit) an M-VAVE MIDI Suite export (.smk37) of the SMK-37 Elite.

Usage:
  python tools/smk37_preset.py FILE                 print the control map
  python tools/smk37_preset.py --build-live IN OUT  write the "Live" preset: IN (factory export) + changes M1, M2, M3

The file format is undocumented. The offsets below were worked out from the factory
Preset 1 export (18 915 bytes) and checked against what Live received in the probes
(docs/FACTORY.md). Fields we don't understand yet are printed raw.

File order vs. hardware banks: in every section the file lists the bank that is NOT
active after power-on first. "Bank A" below = the set that is active after power-on
(knobs CC 30-37, faders CC 68-71, GM pads), as measured in Live.
"""
import sys

BUTTONS = (0x2A, 0x70)            # 70-byte records: type, ch, cc, min, max, len, sysex...
KNOBS = (0xB6, 6, 16)             # mode, type, ch, cc, min, max
PADS = (0x116, 0x4A, 32)          # mode, ch, note, min, max, colour/extra...
FADERS = (0xA57, 5, 8)            # ch, cc, min, max, flag
ALT_PAD_NOTES = (0xA83, 0x42, 16)  # a second 16-note pad table (purpose unknown)

KNOB_MODES = {0: 'absolute', 3: 'relative'}


def hexs(data):
    return ' '.join('%02X' % b for b in data)


def bank_label(index, per_bank):
    """File index -> 'A'/'B' + number (file lists bank B first)."""
    bank = 'B' if index < per_bank else 'A'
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

M3_PADS_A = [40, 41, 42, 43, 48, 49, 50, 51,    # pads A1-A8  (the keyboard's own
             36, 37, 38, 39, 44, 45, 46, 47]    # pads A9-A16  second pad table)


def set_knob(d, file_index, ch, cc, relative=True):
    off = KNOBS[0] + file_index * KNOBS[1]
    d[off:off + 6] = bytes([3, 2, ch - 1, cc, 1, 0x45] if relative else [0, 2, ch - 1, cc, 0, 0x7F])


def set_pad_note(d, file_index, ch, note):
    off = PADS[0] + file_index * PADS[1]
    d[off + 1] = ch - 1
    d[off + 2] = note


def set_fader(d, file_index, ch, cc):
    off = FADERS[0] + file_index * FADERS[1]
    d[off] = ch - 1
    d[off + 1] = cc


def build_live(src, dst):
    d = bytearray(open(src, 'rb').read())
    # M2: K9-K16 (file knobs 1-8) -> CC 38-45, ch 1, relative like K1-K8
    for i in range(8):
        set_knob(d, i, 1, 38 + i)
    # M3: pads A1-A16 (file pads 17-32) -> Drum Rack order, ch 2
    for i, note in enumerate(M3_PADS_A):
        set_pad_note(d, 16 + i, 2, note)
    # M1: the fader bank with CC 64-67 (file faders 1-4, pedal CCs) -> CC 72-75, ch 1
    for i in range(4):
        set_fader(d, i, 1, 72 + i)
    open(dst, 'wb').write(bytes(d))
    changed = sum(1 for a, b in zip(open(src, 'rb').read(), d) if a != b)
    print('wrote %s (%d bytes, %d bytes changed)' % (dst, len(d), changed))


def main(path):
    p = read(path)
    print('# %s (%d bytes)\n' % (path, p['size']))
    print('| Control | Channel | Message | Mode / range | Raw extra |\n|---|---|---|---|---|')
    for b in p['buttons']:
        print('| %s | %d | CC %d | %d-%d | %s |' % (b['name'], b['ch'], b['cc'], b['min'], b['max'], b['extra']))
    for k in sorted(p['knobs'], key=lambda k: (k['bank'], k['n'])):
        label = 'K%d' % (k['n'] if k['bank'] == 'A' else k['n'] + 8)
        print('| %s (bank %s) | %d | CC %d | %s %d-%d | |' % (label, k['bank'], k['ch'], k['cc'],
                                                            k['mode'], k['min'], k['max']))
    for f in sorted(p['faders'], key=lambda f: (f['bank'], f['n'])):
        label = 'F%d' % (f['n'] if f['bank'] == 'A' else f['n'] + 4)
        print('| %s (bank %s) | %d | CC %d | %d-%d | |' % (label, f['bank'], f['ch'], f['cc'], f['min'], f['max']))
    for pad in sorted(p['pads'], key=lambda q: (q['bank'], q['n'])):
        print('| Pad %s%d | %d | note %d | mode %d | %s |' % (pad['bank'], pad['n'], pad['ch'], pad['note'],
                                                            pad['mode'], pad['extra']))
    print('\nSecond pad note table (purpose unknown): %s' % ', '.join(str(n) for n in p['alt_pads']))


if __name__ == '__main__':
    if sys.argv[1] == '--build-live':
        build_live(sys.argv[2], sys.argv[3])
        main(sys.argv[3])
    else:
        main(sys.argv[1])
