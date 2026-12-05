import math
import time

import pytest

import q25_palette_lut
from q25_palette_lut import PaletteMapper

def _raises(fn, exc=ValueError):
    try:
        fn()
    except exc:
        return True
    return False


_PAL = [(0, 0, 0), (255, 255, 255), (255, 0, 0), (2, 2, 2)]


def _m():
    return PaletteMapper(_PAL, 8)


def _q():
    return PaletteMapper(_PAL, 4)


def _run(fn):
    return fn(_m())


def _run_q(fn):
    return fn(_q())


def _under(fn, limit):
    t = time.perf_counter()
    fn()
    return time.perf_counter() - t < limit


def _bench():
    palette = [((i * 4) % 256, (i * 8) % 256, (i * 16) % 256) for i in range(64)]
    mapper = PaletteMapper(palette, 5)
    for i in range(300000):
        mapper.map((i % 256, (i * 3) % 256, (i * 7) % 256))


CASES = [
    ("palette_size", lambda: _m().palette_size() == 4),
    ("exact_black", lambda: _m().map((0, 0, 0)) == (0, 0, 0)),
    ("exact_white", lambda: _m().map((255, 255, 255)) == (255, 255, 255)),
    ("exact_red", lambda: _m().map((255, 0, 0)) == (255, 0, 0)),
    ("near_dark", lambda: _m().map((10, 10, 10)) == (2, 2, 2)),
    ("tie_first", lambda: PaletteMapper([(0, 0, 0), (2, 2, 2)], 8).map((1, 1, 1)) == (0, 0, 0)),
    ("map_many", lambda: _m().map_many([(0, 0, 0), (250, 250, 250)]) == [(0, 0, 0), (255, 255, 255)]),
    ("map_many_empty", lambda: _m().map_many([]) == []),
    ("cache_one_bucket", lambda: _run_q(lambda m: (m.map((10, 10, 10)), m.map((11, 11, 11)), m.cache_size())[2]) == 1),
    ("cache_exact_buckets", lambda: _run(lambda m: (m.map((10, 10, 10)), m.map((200, 200, 200)), m.cache_size())[2]) == 2),
    ("cache_quantized", lambda: _run_q(lambda m: m.map_many([(11, 12, 13), (10, 10, 10)])) == [(2, 2, 2), (2, 2, 2)]),
    ("bad_rgb", lambda: (_m().palette_size(), _raises(lambda: _m().map((1, 2))), _raises(lambda: _m().map((1, 2, 256))), _raises(lambda: _m().map((1, 2, -1))), _raises(lambda: _m().map((1, 2, True))))[1:5] == (True,) * 4),
    ("bad_palette", lambda: (_m().palette_size(), _raises(lambda: PaletteMapper([])), _raises(lambda: PaletteMapper([(0, 0, 300)])), _raises(lambda: PaletteMapper([(0, 0, math.nan)])), _raises(lambda: PaletteMapper(_PAL, 0)), _raises(lambda: PaletteMapper(_PAL, 9)), _raises(lambda: PaletteMapper(_PAL, True)), _raises(lambda: PaletteMapper([(0, 0, True)])))[1:8] == (True,) * 7),
    ("bad_many", lambda: (_m().palette_size(), _raises(lambda: _m().map_many([(0, 0, 0), (0, 0)])))[1]),
    ("perf_300k", lambda: _under(_bench, 1.0)),]


@pytest.mark.parametrize("name,check", CASES, ids=[c[0] for c in CASES])
def test_spec(name, check):
    assert check() is True
