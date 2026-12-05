# SMK37 Instrument: the M-VAVE SMK-37 Elite as a track instrument in Live.
# Everything follows the selected track; keys and pads are never touched.
from .SMK37Instrument import SMK37Instrument


def create_instance(c_instance):
    return SMK37Instrument(c_instance)
