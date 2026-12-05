import math
import time

import pytest

import q25_scanline_fill
from q25_scanline_fill import ScanlineFiller

def _raises(fn, exc=ValueError):
    try:
        fn()
    except exc:
        return True
    return False


def _f():
    return ScanlineFiller(3, 3)


def _run(fn):
    return fn(_f())


def _under(fn, limit):
    t = time.perf_counter()
    fn()
    return time.perf_counter() - t < limit


def _bench():
    walls = []
    for x in range(8, 800, 8):
        for y in range(800):
            walls.append((x, y))
    grid = ScanlineFiller(800, 800, walls)
    for k in range(30):
        grid.fill(k * 8, 0)


CASES = [
    ("empty_fill", lambda: _f().fill(0, 0) == 9),
    ("span_rows", lambda: _run(lambda f: (f.fill(0, 0), f.last_spans())[1]) == 3),
    ("filled_count", lambda: _run(lambda f: (f.fill(0, 0), f.filled_count())[1]) == 9),
    ("is_filled", lambda: _run(lambda f: (f.fill(0, 0), f.is_filled(2, 2))[1]) is True),
    ("refill_zero", lambda: _run(lambda f: (f.fill(0, 0), f.fill(1, 1))[1]) == 0),
    ("wall_split", lambda: ScanlineFiller(3, 3, [(1, 0), (1, 1), (1, 2)]).fill(0, 0) == 3),
    ("start_on_wall", lambda: ScanlineFiller(3, 3, [(0, 0)]).fill(0, 0) == 0),
    ("island", lambda: ScanlineFiller(3, 3, [(1, 1), (1, 0), (0, 1)]).fill(2, 2) == 5),
    ("wide_spans", lambda: (lambda g: (g.fill(0, 0), g.last_spans()))(ScanlineFiller(100, 50)) == (5000, 50)),
    ("reset", lambda: _run(lambda f: (f.fill(0, 0), f.reset(), (f.filled_count(), f.is_filled(0, 0)))[2]) == (0, False)),
    ("duplicate_walls", lambda: ScanlineFiller(3, 3, [(1, 0), (1, 0), (1, 1)]).fill(0, 0) == 7),
    ("bad_fill", lambda: (_f().filled_count(), _raises(lambda: _f().fill(3, 0)), _raises(lambda: _f().fill(-1, 0)), _raises(lambda: _f().fill(True, 0)), _raises(lambda: _f().fill(1.0, 0)))[1:5] == (True,) * 4),
    ("bad_grid", lambda: (_f().filled_count(), _raises(lambda: ScanlineFiller(0, 3)), _raises(lambda: ScanlineFiller(3, -1)), _raises(lambda: ScanlineFiller(3, True)), _raises(lambda: ScanlineFiller(3, 3, [(3, 0)])), _raises(lambda: ScanlineFiller(3, 3, [(True, 0)])), _raises(lambda: ScanlineFiller(3, 3, [(1.0, 0)])))[1:7] == (True,) * 6),
    ("all_walls", lambda: (lambda g: (g.fill(1, 1), g.filled_count()))(ScanlineFiller(2, 2, [(0, 0), (0, 1), (1, 0), (1, 1)])) == (0, 0)),
    ("perf_bands", lambda: _under(_bench, 1.0)),]


@pytest.mark.parametrize("name,check", CASES, ids=[c[0] for c in CASES])
def test_spec(name, check):
    assert check() is True
