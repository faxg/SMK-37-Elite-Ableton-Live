"""Tests for the generated files: they must match tools/smk_map.py and each other.

Run: python tests/test_tools.py
"""
import os
import sys
import tempfile

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
sys.path.insert(0, os.path.join(ROOT, 'tools'))
os.chdir(ROOT)

import pigments_config  # noqa: E402
import smk37_preset  # noqa: E402
import smk_map  # noqa: E402


def test_midi_suite_preset_is_up_to_date():
    with tempfile.TemporaryDirectory() as tmp:
        built = os.path.join(tmp, 'live.smk37')
        smk37_preset.build_live(smk37_preset.FACTORY_PATH, built)
        assert open(built, 'rb').read() == open(smk37_preset.LIVE_PATH, 'rb').read(), \
            'run: python tools/smk37_preset.py --build-live'


def test_midi_suite_preset_matches_map():
    smk37_preset.check_live(smk37_preset.LIVE_PATH)


def test_factory_export_unchanged():
    p = smk37_preset.read(smk37_preset.FACTORY_PATH)
    assert [f['cc'] for f in p['faders']] == [64, 65, 66, 67, 68, 69, 70, 71]
    assert [k['cc'] for k in p['knobs']][8:] == list(range(30, 38))


def test_pigments_config_is_up_to_date():
    path = pigments_config.DEFAULT_PATH
    assert open(path).read() == pigments_config.render(), 'run: python tools/pigments_config.py'


def test_pigments_one_cc_per_param():
    params = [pid for _, pid in pigments_config.assignments()]
    assert len(params) == len(set(params))


def test_pigments_listens_to_what_the_smk_sends():
    sent = set(smk_map.FADER_CCS + [smk_map.PREV_CC, smk_map.NEXT_CC])
    mapped = dict(pigments_config.assignments())
    for cc, pid in smk_map.PIGMENTS_SMK:
        assert cc in sent and mapped[cc] == pid
    for cc in smk_map.KNOB_CCS:                    # relative knobs would make Pigments jump
        assert cc not in mapped, cc


if __name__ == '__main__':
    tests = [(n, f) for n, f in sorted(globals().items()) if n.startswith('test_')]
    for name, func in tests:
        func()
        print('ok  ' + name)
    print('%d tests passed' % len(tests))
