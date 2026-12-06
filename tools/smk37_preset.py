"""Read an M-VAVE MIDI Suite export (.smk37) of the SMK-37 Elite and print its control map.

Usage:  python tools/smk37_preset.py docs/presets/factory-preset1.smk37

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
    main(sys.argv[1])
