"""Write the Pigments MIDI config for the SMK-37 Elite (a .pgtmidi file).

Usage:  python tools/pigments_config.py ["pigments/Pigments - SMK-37 Elite v3.pgtmidi"]

Built from tools/smk_map.py: the SMK's own assignments plus the entries of Pigments'
factory "Generic" config that don't collide with them. Pigments keeps only one CC per
parameter (the last one in the file), so colliding entries are dropped, not appended.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import smk_map  # noqa: E402

DEFAULT_PATH = 'pigments/Pigments - %s.pgtmidi' % smk_map.PIGMENTS_NAME


def assignments():
    smk = dict(smk_map.PIGMENTS_SMK)
    used_params = set(smk.values())
    rows = dict((cc, pid) for cc, pid in smk_map.PIGMENTS_GENERIC
                if cc not in smk and pid not in used_params)
    rows.update(smk)
    params = list(rows.values())
    dupes = set(p for p in params if params.count(p) > 1)
    if dupes:
        raise ValueError('more than one CC for Pigments params %s' % sorted(dupes))
    return sorted(rows.items())


def render(name=smk_map.PIGMENTS_NAME):
    lines = ['<?xml version="1.0" encoding="utf-8"?>', '<rootnode>',
             '\t<midiconfig name="%s" factory="0">' % name]
    lines += ['\t\t<assignment controller="%d" paramid="%d" channel="0"/>' % row for row in assignments()]
    lines += ['\t</midiconfig>', '</rootnode>', '', '']
    return '\n'.join(lines)


def main(path=DEFAULT_PATH):
    os.makedirs(os.path.dirname(path) or '.', exist_ok=True)
    with open(path, 'w', newline='\n') as f:
        f.write(render())
    print('wrote %s' % path)
    for cc, pid in assignments():
        print('  CC %3d -> %s' % (cc, smk_map.PIGMENTS_PARAMS.get(pid, 'param %d' % pid)))


if __name__ == '__main__':
    main(*sys.argv[1:])
