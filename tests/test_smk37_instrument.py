"""Unit tests for SMK37Instrument against a small fake Live API.

Run: python tests/test_smk37_instrument.py   (no Live needed; not a substitute for testing in Live)
"""
import os
import sys, types

# ---- fake Live + _Framework ------------------------------------------------
Live = types.ModuleType('Live')
class _DT: instrument, audio_effect, midi_effect = 1, 2, 4
Live.Device = types.SimpleNamespace(DeviceType=_DT)
Live.MidiMap = types.SimpleNamespace(forward_midi_cc=lambda *a: None, forward_midi_note=lambda *a: None)
Live.Song = types.SimpleNamespace(RecordingQuantization=types.SimpleNamespace(rec_q_sixtenth=5))
sys.modules['Live'] = Live
fw = types.ModuleType('_Framework'); cs = types.ModuleType('_Framework.ControlSurface')
msgs = []
class ControlSurface(object):
    def __init__(self, c): self._c_instance = c
    def show_message(self, m): msgs.append(m)
    def log_message(self, m): msgs.append('LOG ' + m)
    def schedule_message(self, n, f): f()
    def update_display(self): pass
    def receive_midi(self, b): pass
    def build_midi_map(self, h): pass
    def disconnect(self): pass
cs.ControlSurface = ControlSurface
sys.modules['_Framework'] = fw; sys.modules['_Framework.ControlSurface'] = cs

class Listenable(object):
    def __getattr__(self, name):
        if name.startswith('add_') or name.startswith('remove_'):
            return lambda cb: None
        if name.endswith('_has_listener'):
            return lambda cb: True
        raise AttributeError(name)

class P(Listenable):
    def __init__(self, name, lo=0.0, hi=1.0, v=0.0, q=False):
        self.name, self.min, self.max, self.value, self.is_quantized, self.is_enabled = name, lo, hi, v, q, True
    def str_for_value(self, v): return '%.2f' % v
    def begin_gesture(self): pass
    def end_gesture(self): pass

class D(Listenable):
    def __init__(self, name, type_, params, cls='X', chains=None, drum=False):
        self.name, self.type, self.class_name = name, type_, cls
        self.parameters = [P('Device On')] + params
        self.chains = chains or []
        self.can_have_chains = chains is not None
        self.can_have_drum_pads = drum
        self.visible_macro_count = 8
        self.variation_count = 2; self.selected_variation_index = -1
        self.view = Listenable()
    def recall_selected_variation(self): msgs.append('recall %d' % self.selected_variation_index)
    def randomize_macros(self): msgs.append('random')
    def store_variation(self): self.variation_count += 1

class Chain(object):
    def __init__(self, devices): self.devices = devices; self.mixer_device = types.SimpleNamespace(volume=P('Chain Vol'))

class T(Listenable):
    def __init__(self, name, devices, sends=2):
        self.name, self.devices = name, devices
        self.mixer_device = types.SimpleNamespace(sends=[P('Send %s' % c) for c in 'AB'[:sends]])
        self.can_be_armed, self.has_midi_input, self.implicit_arm = True, True, False

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import SMK37_Instrument  # noqa: E402
mod = sys.modules['SMK37_Instrument.SMK37Instrument']
M = mod.SMK37Instrument


def build_set():
    simpler = D('Simpler', 1, [P('Ve Attack'), P('Fe Decay'), P('Ve Decay'), P('Ve Sustain'), P('Ve Release'),
                               P('Filter Freq'), P('Transpose', -48, 48, 0, True)], 'OriginalSimpler')
    keys = D('Keys Rack', 1, [P('Macro %d' % i) for i in range(1, 17)], chains=[Chain([simpler])])
    fx = D('SMK FX', 2, [P('Filter'), P('Delay'), P('Reverb'), P('Drive')], chains=[])
    kick = D('Kick', 1, [P('Transpose', -48, 48, 0, True), P('Ve Decay'), P('Filter Freq')], 'OriginalSimpler')
    drum = D('Drum Rack', 1, [P('Macro %d' % i) for i in range(1, 17)], chains=[], drum=True)
    drum.view = Listenable()
    drum.view.selected_drum_pad = types.SimpleNamespace(name='Kick', chains=[Chain([kick])])
    drums = D('Drums', 1, [P('Macro %d' % i) for i in range(1, 17)], chains=[Chain([drum])])
    echo = D('Echo', 2, [P('Feedback'), P('Dry/Wet')])
    pig = D('Pigments', 1, [P('Macro 1'), P('Macro 2'), P('Macro 3'), P('Macro 4'), P('F1 Cutoff'), P('F1 Reso')]
            + [P('Cfg %d' % i) for i in range(1, 21)], 'PluginDevice')
    pig2 = D('Pigments', 1, [P('Macro %d' % i) for i in range(1, 5)] + [P('Amp Attack')], 'PluginDevice')
    pigrack = D('Pig Rack', 1, [P('Macro %d' % i) for i in range(1, 17)], chains=[Chain([pig2])])
    return dict(keys=T('KEYS', [keys, fx]), drums=T('DRUMS', [drums, echo]),
                pig=T('CHORDS', [pig]), pigrack=T('MELODY', [pigrack]), keys_rack=keys, fx=fx)


class View(Listenable):
    detail_clip = None
    highlighted_clip_slot = None


class Song(Listenable):
    can_undo = can_redo = True
    session_record = False
    metronome = False

    def __init__(self, tracks):
        self.view = View()
        self.tracks = tracks
        self.view.selected_track = tracks[0]

    def undo(self): msgs.append('undo')
    def redo(self): msgs.append('redo')
    def capture_midi(self): msgs.append('capture')


def names(params):
    return [p.name if p is not None else None for p in params]


def make(track_key):
    s = build_set()
    song = Song([s[k] for k in ('keys', 'drums', 'pig', 'pigrack')])
    song.view.selected_track = s[track_key]
    M.song = lambda self: song
    return M(types.SimpleNamespace(handle=lambda: 1)), s, song


def test_rack_macros_and_fx_rack():
    surface, s, _ = make('keys')
    assert names(surface._knob_params)[:8] == ['Macro %d' % i for i in range(1, 9)]
    assert names(surface._fader_params) == ['Ve Attack', 'Ve Decay', 'Ve Sustain', 'Ve Release',
                                            'Filter', 'Delay', 'Reverb', 'Drive']   # macros unmapped: ADSR
    s['keys_rack'].parameters[1].name = 'Cutoff'                                   # a mapped macro
    surface._rebind()
    assert names(surface._fader_params)[:4] == ['Cutoff', 'Macro 2', 'Macro 3', 'Macro 4']


def test_drum_rack_selected_pad():
    surface, _, _ = make('drums')
    assert names(surface._fader_params) == ['Chain Vol', 'Transpose', 'Ve Decay', 'Filter Freq',
                                            'Dry/Wet', None, None, None]


def test_pigments_macros_on_faders():
    surface, _, _ = make('pig')
    assert names(surface._fader_params)[:4] == ['Macro 1', 'Macro 2', 'Macro 3', 'Macro 4']
    assert names(surface._knob_params)[:2] == ['F1 Cutoff', 'F1 Reso']           # knobs skip the macros
    assert names(surface._fader_params)[4:6] == ['Send A', 'Send B']               # no effects: sends


def test_pigments_inside_rack():
    surface, _, _ = make('pigrack')
    assert names(surface._fader_params)[:4] == ['Macro 1', 'Macro 2', 'Macro 3', 'Macro 4']
    assert surface._fader_params[0] is not list(surface._sound.parameters)[1]      # the plug-in's, not the rack's


def test_fader_catch_up_no_jump():
    surface, _, _ = make('keys')
    param = surface._fader_params[0]
    surface._on_fader(0, 64)
    assert param.value == 0.0                     # first touch never jumps
    surface._on_fader(0, 77)
    assert 0.0 < param.value < 77 / 127.0         # closes the gap gradually


def test_relative_knob():
    surface, _, _ = make('pig')
    mod.KNOB_MODE = 'relative_twos'
    try:
        param = surface._knob_params[0]
        param.value = 0.5
        surface._on_knob(0, 3)
        surface._on_knob(0, 126)
        assert abs(param.value - (0.5 + 1 / 128.0)) < 1e-6
    finally:
        mod.KNOB_MODE = 'absolute'


def test_buttons_and_action_pads():
    surface, _, _ = make('keys')
    del msgs[:]
    surface.receive_midi((0xBF, mod.RIGHT_CC, 127))
    assert 'recall 0' in msgs
    for note, expected in ((52, 'capture'), (54, 'undo'), (55, 'redo'), (57, 'random')):
        surface.receive_midi((0x99, note, 100))
        assert expected in msgs, expected


def test_debug_logs_pads_and_ccs():
    surface, _, _ = make('keys')
    mod.DEBUG_MIDI = True
    try:
        del msgs[:]
        surface.receive_midi((0x99, 40, 90))
        surface.receive_midi((0xB0, 74, 3))
        assert msgs == ['LOG SMK37: in 99 28 5A', 'LOG SMK37: in B0 4A 03']
    finally:
        mod.DEBUG_MIDI = False


if __name__ == '__main__':
    tests = [(n, f) for n, f in sorted(globals().items()) if n.startswith('test_')]
    for name, func in tests:
        func()
        print('ok  ' + name)
    print('%d tests passed' % len(tests))
