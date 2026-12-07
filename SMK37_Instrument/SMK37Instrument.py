# SMK37 Instrument  v0.2.1  (Live 12.4)
# Control-surface script for the M-VAVE SMK-37 Elite as a *track instrument*.
#
# The keyboard never navigates Live. Everything follows the SELECTED track
# (with SMC_Mixer_Ring's auto-arm that is also the armed track you are playing).
#
# NOTES ARE SACRED
#   Keys, pad bank A, pitch/mod strips, aftertouch and the sustain pedal are never
#   touched by this script: they go straight to the armed track (Track input ON).
#   The script only takes the knob/fader/button CCs on CTRL_CH and, if
#   ACTION_PADS is on, the notes of pad bank B on PAD_CH.
#
# LAYOUT (see docs/CONCEPT.md and docs/layout.png)
#   K1-K8   (knob bank A)   SOUND page 1  - the track's instrument:
#                           racks = Macros 1-8 · plug-ins = Configured 1-8
#                           (without the Macro 1-4 already on the faders) ·
#                           Live devices = Live's best-of bank
#   K9-K16  (knob bank B)   SOUND page 2  - Macros 9-16 / Configured 9-16 / bank 2
#   F1-F4   (fader bank A)  MACROS 1-4    - Pigments (any plug-in): its Macro 1-4
#                           parameters (must be Configured) · racks: Macros 1-4
#                           when they are mapped. Fallback: Drum Rack = the
#                           selected pad's Volume Tune Decay Tone; synths =
#                           Attack Decay Sustain Release (found by name)
#   F5-F8   (fader bank B)  FX            - first Audio Effect Rack after the
#                           instrument: Macros 1-4 · else Dry/Wet of the first
#                           4 effects · else Sends A-D
#   < >                     previous / next Macro Variation of the instrument rack
#   Pad bank B (optional)   1 Capture MIDI  2 Session Rec  3 Undo  4 Redo
#                           5 Quantize clip 6 Randomize macros 7 Store variation
#                           8 Metronome     9-16 Recall Macro Variation 1-8
#
# STATUS (7 Dec 2026): this v0.2 layout is SUPERSEDED by docs/CONTROL_MODEL.md
# (knobs on the selected device, faders on the Sound with pass-through, < > left to
# the plug-in, action pads on pad bank 2). The MIDI numbers below are placeholders
# that match nothing in preset Live v3, so v0.2 takes no messages. Script v0.3 will
# copy its numbers from tools/smk_map.py (see docs/SETUP.md).
# Probe: set DEBUG_MIDI = 1 or 2, touch the controls, quit Live, read Log.txt.

import re
import Live
from _Framework.ControlSurface import ControlSurface

try:
    from _Generic.Devices import parameter_banks, best_of_parameter_bank
except Exception:                      # Live without _Generic: fall back to raw order
    parameter_banks = None
    best_of_parameter_bank = None

VERSION = 'v0.2.1'
DEBUG_MIDI = False          # probe: 1 = log every CC (except mod/sustain) and pad-channel note
                            #        2 = log EVERYTHING (all notes, CCs, pitch bend; the SMK goes silent)
AUTO_ARM = False            # SMC_Mixer_Ring already auto-arms; turn on if you use the SMK alone
SHOW_VALUES = True          # status bar shows "K3 Cutoff: 1.20 kHz" while you turn

# ---- MIDI map (0-based channels: 15 = MIDI channel 16, 9 = channel 10) -----------
CTRL_CH = 15
KNOB_CCS = list(range(102, 118))   # K1-K8 (bank A), then K9-K16 (bank B)
FADER_CCS = list(range(20, 28))    # F1-F4 (bank A), then F5-F8 (bank B)
LEFT_CC, RIGHT_CC = 28, 29         # < >  (127 on press)
PAD_CH = 9
ACTION_PADS = True                 # False = pad bank B plays notes like bank A
ACTION_PAD_NOTES = list(range(52, 68))

KNOB_MODE = 'absolute'     # 'absolute' | 'relative_twos' | 'relative_offset' | 'relative_signed'
KNOB_SENSITIVITY = 1.0     # relative knobs: 1.0 = full range in ~128 clicks
QUANTIZED_CLICKS = 4       # relative knobs: clicks per step on switch/list parameters
PICKUP_WINDOW = 0.03       # absolute controls count as "caught" within 3 %
GESTURE_IDLE_TICKS = 4     # ~400 ms without movement ends an automation touch
QUANTIZE_GRID = 'sixteenth'

NOTE_ON, NOTE_OFF, CC = 0x90, 0x80, 0xB0
KNOB_INDEX = dict((cc, i) for i, cc in enumerate(KNOB_CCS))
FADER_INDEX = dict((cc, i) for i, cc in enumerate(FADER_CCS))
PAD_INDEX = dict((n, i) for i, n in enumerate(ACTION_PAD_NOTES))
PAD_ACTIONS = ['capture', 'session_rec', 'undo', 'redo',
               'quantize', 'randomize', 'store_variation', 'metronome'] + \
              ['variation'] * 8

ENV_WORDS = ('attack', 'decay', 'sustain', 'release')
ENV_PREFER = ('amp', 've ', 'aeg', 'vol', 'env 1', 'ae ', 'env1')
PLUGIN_CLASSES = ('PluginDevice', 'AuPluginDevice')
PLUGIN_MACRO = re.compile(r'^\s*(?:macro|mcr|m)\s*([1-4])\s*$', re.I)
DEFAULT_MACRO = re.compile(r'^Macro \d+$')
PASS_THROUGH_CCS = (1, 64)       # mod strip, sustain: never taken, not even in DEBUG


def _norm(param):
    span = param.max - param.min
    return (param.value - param.min) / span if span else 0.0


def _set_norm(param, t):
    t = max(0.0, min(1.0, t))
    value = param.min + t * (param.max - param.min)
    if param.is_quantized:
        value = float(round(value))
    if value != param.value:
        param.value = value


class SMK37Instrument(ControlSurface):

    def __init__(self, c_instance):
        ControlSurface.__init__(self, c_instance)
        self._track = None
        self._sound = None            # the instrument (or first device) of the track
        self._drum = None             # Drum Rack inside it, if any
        self._knob_params = [None] * len(KNOB_CCS)
        self._fader_params = [None] * len(FADER_CCS)
        self._fader_mode = ''
        self._fx_mode = ''
        self._hw = {}                 # ('k'|'f', index) -> last hardware position 0..1
        self._accum = {}              # relative clicks collected for quantized params
        self._gestures = {}           # key -> [param, idle ticks]
        self._listened = []           # (subject, property, callback)
        self._rebind_pending = False
        self._message = None
        self.song().view.add_selected_track_listener(self._request_rebind)
        self.schedule_message(2, self._rebind)
        self.show_message('SMK37 Instrument %s: ready' % VERSION)
        self.log_message('SMK37 Instrument %s: loaded' % VERSION)

    # ------------------------------------------------------- MIDI routing
    def build_midi_map(self, midi_map_handle):
        ControlSurface.build_midi_map(self, midi_map_handle)
        script = self._c_instance.handle()
        if DEBUG_MIDI:                                  # probe: see every CC
            full = DEBUG_MIDI == 2
            for ch in range(16):
                for cc in range(128):
                    if full or cc not in PASS_THROUGH_CCS:
                        Live.MidiMap.forward_midi_cc(script, midi_map_handle, ch, cc)
                for note in range(128):                 # 1: pads only (keys are on ch 1)
                    if full or ch == PAD_CH:
                        Live.MidiMap.forward_midi_note(script, midi_map_handle, ch, note)
                if full:
                    Live.MidiMap.forward_midi_pitchbend(script, midi_map_handle, ch)
        else:
            for cc in KNOB_CCS + FADER_CCS + [LEFT_CC, RIGHT_CC]:
                Live.MidiMap.forward_midi_cc(script, midi_map_handle, CTRL_CH, cc)
        if ACTION_PADS:
            for note in ACTION_PAD_NOTES:
                Live.MidiMap.forward_midi_note(script, midi_map_handle, PAD_CH, note)

    def receive_midi(self, midi_bytes):
        if DEBUG_MIDI:
            self.log_message('SMK37: in %s' % ' '.join('%02X' % b for b in midi_bytes))
        if len(midi_bytes) == 3:
            status, channel = midi_bytes[0] & 0xF0, midi_bytes[0] & 0x0F
            number, value = midi_bytes[1], midi_bytes[2]
            if status == CC and channel == CTRL_CH:
                if number in KNOB_INDEX:
                    self._safe(self._on_knob, KNOB_INDEX[number], value)
                elif number in FADER_INDEX:
                    self._safe(self._on_fader, FADER_INDEX[number], value)
                elif number in (LEFT_CC, RIGHT_CC) and value > 0:
                    self._safe(self._step_variation, -1 if number == LEFT_CC else 1)
                return
            if status in (NOTE_ON, NOTE_OFF) and channel == PAD_CH and number in PAD_INDEX:
                if status == NOTE_ON and value > 0:
                    self._safe(self._on_action_pad, PAD_INDEX[number])
                return
            if DEBUG_MIDI == 2 or (DEBUG_MIDI and (status == CC or channel == PAD_CH)):
                return                                  # probe: logged above
        ControlSurface.receive_midi(self, midi_bytes)

    def handle_nonsysex(self, midi_bytes):
        pass

    def _safe(self, func, *args):
        try:
            func(*args)
        except Exception as e:
            self.log_message('SMK37: error %s' % e)

    # ------------------------------------------------------ knobs, faders
    def _on_knob(self, index, value):
        param = self._knob_params[index]
        key = ('k', index)
        if KNOB_MODE == 'absolute':
            self._absolute(key, param, value / 127.0)
        elif param is not None:
            self._relative(key, param, self._decode_relative(value))
        self._feedback('K%d' % (index + 1), param)

    def _on_fader(self, index, value):
        param = self._fader_params[index]
        self._absolute(('f', index), param, value / 127.0)
        self._feedback('F%d' % (index + 1), param)

    def _decode_relative(self, value):
        if KNOB_MODE == 'relative_offset':          # 64 = no change
            return value - 64
        if KNOB_MODE == 'relative_signed':          # 1..63 up, 65..127 down
            return -(value - 64) if value > 64 else value
        return value - 128 if value > 64 else value  # two's complement

    def _relative(self, key, param, delta):
        if not delta or not param.is_enabled:
            return
        if param.is_quantized:
            acc = self._accum.get(key, 0) + delta
            steps = int(acc / QUANTIZED_CLICKS)
            self._accum[key] = acc - steps * QUANTIZED_CLICKS
            if not steps:
                return
            value = max(param.min, min(param.max, param.value + steps))
            self._touch(key, param)
            param.value = value
            return
        self._touch(key, param)
        _set_norm(param, _norm(param) + delta * KNOB_SENSITIVITY / 128.0)

    def _absolute(self, key, param, hw):
        """Value-scaling catch-up (same feel as the SMC faders): no jumps."""
        previous = self._hw.get(key)
        self._hw[key] = hw
        if param is None or not param.is_enabled:
            return
        current = _norm(param)
        if abs(hw - current) <= PICKUP_WINDOW or previous is None:
            target = hw if abs(hw - current) <= PICKUP_WINDOW else current
        elif hw > previous:
            target = current + (hw - previous) * (1.0 - current) / max(1e-6, 1.0 - previous)
        elif hw < previous:
            target = current - (previous - hw) * current / max(1e-6, previous)
        else:
            target = current
        if abs(target - hw) <= PICKUP_WINDOW:
            target = hw
        if abs(target - current) > 1e-6:
            self._touch(key, param)
            _set_norm(param, target)

    def _touch(self, key, param):
        gesture = self._gestures.get(key)
        if gesture is None or gesture[0] != param:
            if gesture is not None:
                self._release(key)
            try:
                param.begin_gesture()
            except Exception:
                pass
        self._gestures[key] = [param, 0]

    def _release(self, key):
        param, _ = self._gestures.pop(key)
        try:
            param.end_gesture()
        except Exception:
            pass

    def _release_all(self):
        for key in list(self._gestures):
            self._release(key)

    def _tick_gestures(self):
        for key in list(self._gestures):
            gesture = self._gestures[key]
            if gesture[1] >= GESTURE_IDLE_TICKS:
                self._release(key)
            else:
                gesture[1] += 1

    def _feedback(self, label, param):
        if not SHOW_VALUES:
            return
        if param is None:
            self._message = 'SMK %s: -' % label
            return
        try:
            text = param.str_for_value(param.value)
        except Exception:
            text = str(param)
        self._message = 'SMK %s %s: %s' % (label, param.name, text)

    # ------------------------------------------------------------ racks
    def _rack(self):
        sound = self._sound
        return sound if sound is not None and sound.can_have_chains else None

    def _step_variation(self, delta):
        rack = self._rack()
        count = getattr(rack, 'variation_count', 0) if rack else 0
        if not count:
            self.show_message('SMK: no Macro Variations on this instrument')
            return
        index = rack.selected_variation_index
        index = (index + delta) % count if index >= 0 else (0 if delta > 0 else count - 1)
        self._recall_variation(rack, index)

    def _recall_variation(self, rack, index):
        count = getattr(rack, 'variation_count', 0) if rack else 0
        if index >= count:
            self.show_message('SMK: variation %d is empty (%d stored)' % (index + 1, count))
            return
        rack.selected_variation_index = index
        rack.recall_selected_variation()
        self.show_message('SMK: %s variation %d/%d' % (rack.name, index + 1, count))

    # ------------------------------------------------------- action pads
    def _on_action_pad(self, index):
        action = PAD_ACTIONS[index]
        song = self.song()
        if action == 'capture':
            if getattr(song, 'can_capture_midi', True):
                song.capture_midi()
                self.show_message('SMK: Capture MIDI')
        elif action == 'session_rec':
            song.session_record = not song.session_record
        elif action == 'undo':
            if song.can_undo:
                song.undo()
                self.show_message('SMK: Undo')
        elif action == 'redo':
            if song.can_redo:
                song.redo()
                self.show_message('SMK: Redo')
        elif action == 'quantize':
            self._quantize_clip()
        elif action == 'randomize':
            rack = self._rack()
            if rack is not None:
                rack.randomize_macros()
                self.show_message('SMK: %s macros randomized (Undo = pad 3)' % rack.name)
        elif action == 'store_variation':
            rack = self._rack()
            if rack is not None:
                rack.store_variation()
                self.show_message('SMK: stored variation %d' % rack.variation_count)
        elif action == 'metronome':
            song.metronome = not song.metronome
        elif action == 'variation':
            rack = self._rack()
            if rack is not None:
                self._recall_variation(rack, index - 8)

    def _quantize_clip(self):
        song = self.song()
        clip = song.view.detail_clip
        if clip is None or getattr(clip, 'canonical_parent', None) is None:
            slot = song.view.highlighted_clip_slot
            clip = slot.clip if slot is not None and slot.has_clip else None
        if clip is None or not clip.is_midi_clip:
            self.show_message('SMK: no MIDI clip to quantize')
            return
        grid = getattr(Live.Song.RecordingQuantization, 'rec_q_sixtenth', None)
        if grid is None:
            grid = getattr(Live.Song.RecordingQuantization, 'rec_q_sixteenth')
        clip.quantize(grid, 1.0)
        self.show_message('SMK: quantized %s to 1/16' % (clip.name or 'clip'))

    # ------------------------------------------------- follow the track
    def _request_rebind(self):
        if not self._rebind_pending:
            self._rebind_pending = True
            self.schedule_message(1, self._rebind)

    def _listen(self, subject, prop, callback):
        try:
            getattr(subject, 'add_%s_listener' % prop)(callback)
            self._listened.append((subject, prop, callback))
        except Exception as e:
            self.log_message('SMK37: cannot listen to %s (%s)' % (prop, e))

    def _unlisten_all(self):
        for subject, prop, callback in self._listened:
            try:
                if getattr(subject, '%s_has_listener' % prop)(callback):
                    getattr(subject, 'remove_%s_listener' % prop)(callback)
            except Exception:
                pass
        self._listened = []

    def _rebind(self):
        self._rebind_pending = False
        self._release_all()
        self._unlisten_all()
        self._accum.clear()
        if AUTO_ARM:
            self._safe(self._auto_arm)
        track = self.song().view.selected_track
        self._track = track
        self._listen(track, 'devices', self._request_rebind)
        sound = self._find_sound_device(track)
        self._sound = sound
        self._drum = self._find_drum_rack(sound)
        if self._drum is not None:
            self._listen(self._drum.view, 'selected_drum_pad', self._request_rebind)
        rack = self._rack()
        if rack is not None:
            self._listen(rack, 'visible_macro_count', self._request_rebind)
        self._knob_params = self._knob_targets(sound)
        self._fader_params = self._fader_targets(sound) + self._fx_targets(track, sound)
        self._announce()

    def _find_sound_device(self, track):
        devices = list(track.devices)
        for device in devices:
            if device.type == Live.Device.DeviceType.instrument:
                return device
        for device in devices:                  # audio tracks: first effect
            if device.type != Live.Device.DeviceType.midi_effect:
                return device
        return None

    def _find_drum_rack(self, device, depth=0):
        if device is None or depth > 4:
            return None
        if device.can_have_drum_pads:
            return device
        if device.can_have_chains:
            for chain in device.chains:
                for inner in chain.devices:
                    found = self._find_drum_rack(inner, depth + 1)
                    if found is not None:
                        return found
        return None

    def _inner_instrument(self, device, depth=0):
        """The synth that actually makes the sound (looks inside racks)."""
        if device is None or depth > 4 or device.can_have_drum_pads:
            return None
        if not device.can_have_chains:
            return device
        for chain in device.chains:
            for inner in chain.devices:
                if inner.type == Live.Device.DeviceType.instrument:
                    return self._inner_instrument(inner, depth + 1)
        return None

    # --------------------------------------------------------- targets
    def _knob_targets(self, device):
        count = len(KNOB_CCS)
        if device is None:
            return [None] * count
        params = list(device.parameters)
        if device.can_have_chains:                       # rack: Macros 1-16
            visible = getattr(device, 'visible_macro_count', 16)
            macros = params[1:17]
            targets = [p if i < visible else None for i, p in enumerate(macros)]
        elif device.class_name in PLUGIN_CLASSES or parameter_banks is None:
            macros = self._plugin_macros(device)         # plug-in: Configured order,
            targets = [p for p in params[1:] if p not in macros][:16]   # minus faders
        else:
            targets = self._native_banks(device)
        targets = list(targets)[:count]
        return targets + [None] * (count - len(targets))

    def _native_banks(self, device):
        try:
            banks = [list(b) for b in parameter_banks(device)]
            best = list(best_of_parameter_bank(device)) if best_of_parameter_bank else []
        except Exception as e:
            self.log_message('SMK37: banks failed %s' % e)
            return list(device.parameters)[1:17]
        page_a = best if any(best) else (banks[0] if banks else [])
        rest = [b for b in banks if b != page_a]
        page_b = rest[0] if rest else []
        page_a = (page_a + [None] * 8)[:8]
        page_b = (page_b + [None] * 8)[:8]
        return page_a + page_b

    def _find_param(self, device, words, prefer=()):
        if device is None:
            return None
        params = list(device.parameters)[1:]
        for word in words:
            hits = [p for p in params if word in p.name.lower()]
            for pref in prefer:
                for p in hits:
                    if pref in p.name.lower():
                        return p
            if hits:
                return hits[0]
        return None

    def _plugin_macros(self, device):
        if device is None or device.class_name not in PLUGIN_CLASSES:
            return []
        found = {}
        for p in list(device.parameters)[1:]:
            match = PLUGIN_MACRO.match(p.name)
            if match and match.group(1) not in found:
                found[match.group(1)] = p
        return [found[k] for k in '1234' if k in found]

    def _fader_targets(self, sound):
        """F1-F4: the instrument's Macros 1-4, else pad / envelope fallback."""
        if sound is not None:
            plugin = self._plugin_macros(sound) or \
                self._plugin_macros(self._inner_instrument(sound))
            if sound.can_have_chains:
                macros = list(sound.parameters)[1:5]
                if any(not DEFAULT_MACRO.match(p.name) for p in macros):
                    self._fader_mode = 'Macros 1-4'
                    return macros
            if plugin:
                self._fader_mode = 'Macros 1-4'
                found = dict((PLUGIN_MACRO.match(p.name).group(1), p) for p in plugin)
                return [found.get(k) for k in '1234']
        return self._envelope_targets(sound)

    def _envelope_targets(self, sound):
        if self._drum is not None:
            pad = self._drum.view.selected_drum_pad
            chain = pad.chains[0] if pad is not None and len(pad.chains) else None
            if chain is not None:
                self._fader_mode = 'pad %s' % pad.name
                inner = chain.devices[0] if len(chain.devices) else None
                return [chain.mixer_device.volume,
                        self._find_param(inner, ('transpose', 'tune', 'pitch')),
                        self._find_param(inner, ('decay', 'release', 'length'), ('ve ', 'amp')),
                        self._find_param(inner, ('filter freq', 'frequency', 'tone', 'cutoff'))]
            self._fader_mode = 'no pad selected'
            return [None] * 4
        synth = self._inner_instrument(sound)
        targets = [self._find_param(synth, (word,), ENV_PREFER) for word in ENV_WORDS]
        self._fader_mode = 'envelope' if any(targets) else 'no envelope found'
        return targets

    def _fx_targets(self, track, sound):
        devices = list(track.devices)
        start = devices.index(sound) + 1 if sound in devices else 0
        effects = [d for d in devices[start:] if d.type == Live.Device.DeviceType.audio_effect]
        if effects and effects[0].can_have_chains:
            self._fx_mode = '%s macros' % effects[0].name
            return (list(effects[0].parameters)[1:5] + [None] * 4)[:4]
        wets = []
        for device in effects:
            for p in list(device.parameters)[1:]:
                if p.name.lower() in ('dry/wet', 'dry wet', 'mix'):
                    wets.append(p)
                    break
            if len(wets) == 4:
                break
        if wets:
            self._fx_mode = 'Dry/Wet'
            return wets + [None] * (4 - len(wets))
        sends = list(track.mixer_device.sends)[:4]
        self._fx_mode = 'Sends' if sends else 'none'
        return sends + [None] * (4 - len(sends))

    def _announce(self):
        track = self._track.name if self._track is not None else '-'
        sound = self._sound.name if self._sound is not None else 'no device'
        self.show_message('SMK: %s > %s | F1-4 %s | F5-8 %s'
                          % (track, sound, self._fader_mode, self._fx_mode))
        if DEBUG_MIDI:
            def names(params):
                return ', '.join(p.name if p is not None else '-' for p in params)
            self.log_message('SMK37: knobs %s' % names(self._knob_params))
            self.log_message('SMK37: faders %s' % names(self._fader_params))

    # ----------------------------------------------------------- auto-arm
    def _auto_arm(self):
        selected = self.song().view.selected_track
        for track in self.song().tracks:
            if not track.can_be_armed:
                continue
            want = track == selected and track.has_midi_input
            try:
                if track.implicit_arm != want:
                    track.implicit_arm = want
            except Exception:
                pass

    # ---------------------------------------------------------- display tick
    def update_display(self):
        ControlSurface.update_display(self)
        self._safe(self._tick_gestures)
        if self._message:
            self.show_message(self._message)
            self._message = None

    # ----------------------------------------------------------- teardown
    def disconnect(self):
        try:
            self.song().view.remove_selected_track_listener(self._request_rebind)
        except Exception:
            pass
        self._unlisten_all()
        self._release_all()
        ControlSurface.disconnect(self)
