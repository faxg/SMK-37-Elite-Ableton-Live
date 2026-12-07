"""Draw the reference card docs/layout.svg from tools/smk_map.py.

Usage:  python tools/layout_card.py            (then: rsvg-convert docs/layout.svg -o docs/layout.png)
Physical positions are approximate.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import smk_map as m  # noqa: E402

W, H = 1600, 990
BLUE, GREEN, ORANGE, PURPLE, GREY, TEAL, DARK = '#1c7ed6', '#2f9e44', '#e8590c', '#7048e8', '#868e96', '#0c8599', '#212529'
NOTE_NAMES = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']
out = []


def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def t(x, y, s, size=13, weight='normal', fill=DARK, anchor='start'):
    out.append('<text x="%s" y="%s" font-size="%s" font-weight="%s" fill="%s" text-anchor="%s">%s</text>'
               % (x, y, size, weight, fill, anchor, esc(s)))


def r(x, y, w, h, fill='#fff', stroke='#495057', sw=2, rx=6):
    out.append('<rect x="%s" y="%s" width="%s" height="%s" rx="%s" fill="%s" stroke="%s" stroke-width="%s"/>'
               % (x, y, w, h, rx, fill, stroke, sw))


def note_name(n):
    return '%s%d' % (NOTE_NAMES[n % 12], n // 12 - 2)       # Live: 36 = C1


def draw():
    out.append('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" '
               'font-family="DejaVu Sans, Arial, sans-serif">' % (W, H, W, H))
    out.append('<rect width="%d" height="%d" fill="#fff"/>' % (W, H))
    t(40, 42, 'SMK-37 Elite → Ableton Live 12.4 · setup "%s"' % m.VERSION, 26, 'bold')
    t(40, 68, 'No navigation: the SMK plays and shapes the selected track. Bank 1 = main set '
              '(KNOB BANK / FADER BANK, both together for the pads).', 14, fill='#495057')
    r(30, 88, 1540, 560, '#f1f3f5', GREY, 2, 18)

    for name, x in (('PITCH', 70), ('MOD', 130)):
        r(x, 120, 34, 150, '#dee2e6', '#495057', 2, 10)
        t(x + 17, 290, name, 12, 'bold', '#495057', 'middle')
    t(117, 312, 'to the track', 12, fill=GREEN, anchor='middle')

    r(200, 120, 140, 95, '#343a40', DARK, 2, 6)
    t(270, 165, 'display', 13, fill='#ced4da', anchor='middle')

    btns = [('KNOB BANK', 'K1-8 ⇄ K9-16', BLUE), ('FADER BANK', 'F1-4 ⇄ F5-8', ORANGE),
            ('◀', 'prev preset', PURPLE), ('▶', 'next preset', PURPLE),
            ('OCT −', 'keys only', GREY), ('OCT +', 'keys only', GREY)]
    for i, (lab, sub, col) in enumerate(btns):
        x, y = 380 + (i % 2) * 105, 120 + (i // 2) * 62
        r(x, y, 92, 30, '#fff', col, 2.5, 5)
        t(x + 46, y + 20, lab, 12, 'bold', col, 'middle')
        t(x + 46, y + 46, sub, 10.5, fill=col, anchor='middle')
    t(437, 320, '◀ ▶ = CC %d / %d: the plug-in' % (m.PREV_CC, m.NEXT_CC), 11, fill=PURPLE, anchor='middle')
    t(437, 335, '(Pigments MIDI config)', 11, fill=PURPLE, anchor='middle')

    kx0 = 640
    t(kx0 - 20, 112, 'KNOBS: the selected device (script v0.3, planned)', 13, 'bold', BLUE)
    for i in range(8):
        cx = kx0 + i * 70
        out.append('<circle cx="%d" cy="150" r="20" fill="#dee2e6" stroke="#495057" stroke-width="2"/>' % cx)
        out.append('<line x1="%d" y1="150" x2="%d" y2="132" stroke="%s" stroke-width="3"/>' % (cx, cx, DARK))
        t(cx, 188, 'K%d · CC %d' % (i + 1, m.KNOB_CCS[i]), 10.5, 'bold', BLUE, 'middle')
        t(cx, 204, 'K%d · CC %d' % (i + 9, m.KNOB_CCS[i + 8]), 10, fill='#5c7cfa', anchor='middle')
    t(kx0 - 20, 226, 'bank 1 = page 1, bank 2 = page 2: rack Macros · plug-in Configured · Live device banks. '
                     'Relative (no jumps).', 10.5, fill=GREY)

    t(kx0 - 20, 258, 'PADS bank 1: Drum Rack order, ch %d' % m.PAD_CH, 13, 'bold', TEAL)
    for row in range(2):
        for i in range(8):
            x, y = kx0 - 25 + i * 70, 270 + row * 62
            r(x, y, 60, 52, '#e3fafc', TEAL, 2, 7)
            n = m.DRUM_PADS[row * 8 + i]
            t(x + 30, y + 20, 'pad %d' % (row * 8 + i + 1), 10, fill=GREY, anchor='middle')
            t(x + 30, y + 40, '%s (%d)' % (note_name(n), n), 11, 'bold', TEAL, 'middle')
    t(kx0 - 20, 410, 'Left 4 × 2 = Drum Rack pads C1-G1, right 4 × 2 = G#1-D#2.', 10.5, fill=GREY)
    t(kx0 - 20, 426, 'Pad bank 2: action pads (script v0.3, planned).', 10.5, fill=GREY)

    ox = 1250
    t(ox, 112, 'ONBOARD (keyboard only)', 13, 'bold', '#495057')
    onboard = ['ARP', 'NOTE RPT', 'SCALE', 'CHORD', 'GLOBE', 'BT', 'PATCH', 'PARA', 'FX', 'SEQ', 'SEQ ▶', 'SEQ ●']
    for i, lab in enumerate(onboard):
        x, y = ox + (i % 6) * 52, 125 + (i // 6) * 40
        r(x, y, 46, 28, '#fff', '#adb5bd', 1.5, 5)
        t(x + 23, y + 18, lab, 8.5, 'bold', '#495057', 'middle')
    t(ox, 222, 'send nothing to Live; modes persist', 11, fill='#495057')

    bank1 = ['Macro 1', 'Macro 2', 'Macro 3', 'Macro 4']
    bank2 = ['Attack', 'Decay', 'Sustain', 'Release']
    t(ox, 262, 'FADERS', 13, 'bold', ORANGE)
    for i in range(4):
        x = ox + 30 + i * 75
        r(x - 4, 275, 8, 150, '#adb5bd', '#adb5bd', 0, 4)
        r(x - 18, 330, 36, 20, '#495057', '#495057', 0, 4)
        t(x, 445, 'F%d %s' % (i + 1, bank1[i]), 11, 'bold', ORANGE, 'middle')
        t(x, 461, 'CC %d' % m.FADER_CCS[i], 10, fill=ORANGE, anchor='middle')
        t(x, 482, 'F%d %s' % (i + 5, bank2[i]), 11, 'bold', '#d9480f', 'middle')
        t(x, 498, 'CC %d' % m.FADER_CCS[i + 4], 10, fill='#d9480f', anchor='middle')
    t(ox, 525, 'Pigments: Macro 1-4 / Amp envelope', 10.5, fill=ORANGE)
    t(ox, 541, 'Script (planned): Sound Macros 1-8,', 10.5, fill=GREY)
    t(ox, 557, 'else pass through to the track', 10.5, fill=GREY)

    kx, ky, whites = 70, 470, 22
    ww = 1080.0 / whites
    for i in range(whites):
        out.append('<rect x="%.1f" y="%d" width="%.1f" height="150" fill="#fff" stroke="#495057" stroke-width="1.5"/>'
                   % (kx + i * ww, ky, ww))
    for i in range(whites - 1):
        if i % 7 in (0, 1, 3, 4, 5):
            out.append('<rect x="%.1f" y="%d" width="%.1f" height="92" fill="%s"/>'
                       % (kx + (i + 1) * ww - ww * 0.3, ky, ww * 0.6, DARK))
    t(kx, ky - 12, 'KEYS (37) + sustain pedal: ch %d → the armed track' % m.KEY_CH, 13, 'bold', GREEN)

    y0 = 690
    t(40, y0, 'Three parts that must match (docs/SETUP.md)', 18, 'bold')
    rows = [('Part', 'Version', 'Status'),
            ('1  MIDI Suite preset (what the keyboard sends)', 'MIDI Suite - %s.smk37' % m.PRESET_NAME, 'tested 7 Dec'),
            ('2  Pigments MIDI config (what Pigments does with it)', 'Pigments - %s.pgtmidi' % m.PIGMENTS_NAME, 'tested 7 Dec'),
            ('3  Live: ports, script, rack templates', 'SMK37_Instrument v0.2 (passes everything)', 'v0.3 next')]
    for j, row in enumerate(rows):
        y = y0 + 34 + j * 27
        for c, cell in zip((40, 560, 1060), row):
            t(c, y, cell, 13, 'bold' if j == 0 or c == 40 else 'normal', DARK if j else '#495057')
        if j == 0:
            out.append('<line x1="40" y1="%d" x2="1560" y2="%d" stroke="#ced4da" stroke-width="1"/>' % (y + 8, y + 8))
    y1 = y0 + 34 + len(rows) * 27 + 25
    t(40, y1, 'Rules', 16, 'bold')
    for k, line in enumerate([
            'The SMK never selects tracks or scenes. The SMC-Mixer navigates; the SMK plays and shapes what is selected.',
            'Faders = the track\'s Sound (instrument macros). Knobs = the selected device. ◀ ▶ = presets inside the plug-in.',
            'A CC the script takes never reaches the plug-in. The script never takes ◀ ▶ (CC 56 / 57).',
            'Pigments keeps one CC per parameter (the last one in its config). Physical positions are approximate.']):
        t(40, y1 + 24 + k * 22, '· ' + line, 13, fill='#343a40')
    out.append('</svg>')


def main(path='docs/layout.svg'):
    draw()
    with open(path, 'w') as f:
        f.write('\n'.join(out))
    print('wrote %s' % path)


if __name__ == '__main__':
    main(*sys.argv[1:])
