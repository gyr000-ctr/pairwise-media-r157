import math
import time

import pytest

import q25_hist_eq
from q25_hist_eq import HistEqualizer

def _raises(fn, exc=ValueError):
    try:
        fn()
    except exc:
        return True
    return False


def _h():
    return HistEqualizer([0, 0, 1, 1, 2, 3])


def _run(fn):
    return fn(_h())


def _under(fn, limit):
    t = time.perf_counter()
    fn()
    return time.perf_counter() - t < limit


def _bench():
    pixels = [(i * 37) % 256 for i in range(300000)]
    eq = HistEqualizer(pixels)
    eq.apply_many(pixels)


CASES = [
    ("levels", lambda: _h().levels() == 256),
    ("histogram_low", lambda: _h().histogram()[0] == 2 and _h().histogram()[1] == 2),
    ("histogram_tail", lambda: _h().histogram()[2] == 1 and _h().histogram()[3] == 1),
    ("lut_zero", lambda: _h().lut()[0] == 0),
    ("lut_mid", lambda: _h().lut()[1] == 127),
    ("lut_high", lambda: _h().lut()[3] == 255),
    ("lut_empty_level", lambda: _h().lut()[200] == 255),
    ("apply_one", lambda: _h().apply(2) == 191),
    ("apply_many", lambda: _h().apply_many([0, 1, 2, 3]) == [0, 127, 191, 255]),
    ("empty_identity", lambda: HistEqualizer([]).lut()[200] == 200 and HistEqualizer([]).apply_many([0, 255]) == [0, 255]),
    ("single_pixel", lambda: HistEqualizer([5]).lut()[5] == 0 and HistEqualizer([5]).apply(0) == 0),
    ("bits_two", lambda: HistEqualizer([0, 0, 0, 1], 2).apply_many([0, 1, 3]) == [0, 3, 3]),
    ("bits_identity", lambda: HistEqualizer([0, 1, 2, 3], 2).apply(2) == 2),
    ("bad_inputs", lambda: (_h().levels(), _raises(lambda: _h().apply(256)), _raises(lambda: _h().apply(-1)), _raises(lambda: _h().apply(True)), _raises(lambda: _h().apply(math.nan)), _raises(lambda: _h().apply(2.5)), _raises(lambda: HistEqualizer([0], 0)), _raises(lambda: HistEqualizer([0], 17)), _raises(lambda: HistEqualizer([0], True)), _raises(lambda: _h().apply(math.inf)), _raises(lambda: HistEqualizer([0], 8.0)))[1:11] == (True,) * 10),
    ("perf_300k", lambda: _under(_bench, 1.0)),]


@pytest.mark.parametrize("name,check", CASES, ids=[c[0] for c in CASES])
def test_spec(name, check):
    assert check() is True
