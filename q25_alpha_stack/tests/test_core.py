import math
import time

import pytest

import q25_alpha_stack
from q25_alpha_stack import AlphaStack

def _raises(fn, exc=ValueError):
    try:
        fn()
    except exc:
        return True
    return False


def _a():
    return AlphaStack(2, 2)


def _run(fn):
    return fn(_a())


def _under(fn, limit):
    t = time.perf_counter()
    fn()
    return time.perf_counter() - t < limit


def _bench():
    canvas = AlphaStack(200, 200)
    for i in range(100000):
        canvas.paint(i % 200, (i * 7) % 200, (i % 256, (i * 3) % 256, (i * 5) % 256, 128))
    canvas.flatten()


CASES = [
    ("empty_pixel", lambda: _a().pixel(0, 0) == (0, 0, 0, 0)),
    ("paint_opaque", lambda: _run(lambda a: (a.paint(0, 0, (10, 20, 30, 255)), a.pixel(0, 0))[1]) == (10, 20, 30, 255)),
    ("replace_opaque", lambda: _run(lambda a: (a.paint(0, 0, (10, 20, 30, 255)), a.paint(0, 0, (40, 50, 60, 255)), a.pixel(0, 0))[2]) == (40, 50, 60, 255)),
    ("half_alpha", lambda: _run(lambda a: (a.paint(0, 0, (255, 255, 255, 128)), a.pixel(0, 0))[1]) == (255, 255, 255, 128)),
    ("two_half", lambda: _run(lambda a: (a.paint(0, 0, (255, 0, 0, 128)), a.paint(0, 0, (0, 0, 255, 128)), a.pixel(0, 0))[2]) == (84, 0, 170, 191)),
    ("two_layers", lambda: _run(lambda a: (a.paint(0, 0, (255, 0, 0, 255)), a.push_layer(), a.paint(0, 0, (0, 0, 255, 128)), a.pixel(0, 0))[3]) == (127, 0, 128, 255)),
    ("zero_alpha", lambda: _run(lambda a: (a.paint(0, 0, (255, 255, 255, 0)), a.pixel(0, 0))[1]) == (0, 0, 0, 0)),
    ("flatten_len", lambda: len(_a().flatten()) == 4),
    ("flatten_order", lambda: _run(lambda a: (a.paint(1, 0, (7, 8, 9, 255)), a.flatten()[1])[1]) == (7, 8, 9, 255)),
    ("clear_reset", lambda: _run(lambda a: (a.paint(0, 0, (1, 2, 3, 255)), a.push_layer(), a.clear(), (a.pixel(0, 0), len(a.flatten())))[3]) == ((0, 0, 0, 0), 4)),
    ("bad_coord", lambda: (_a().pixel(0, 0), _raises(lambda: _a().paint(-1, 0, (1, 2, 3, 255))), _raises(lambda: _a().paint(0, 2, (1, 2, 3, 255))), _raises(lambda: _a().paint(True, 0, (1, 2, 3, 255))))[1:4] == (True, True, True)),
    ("bad_rgba", lambda: (_a().pixel(0, 0), _raises(lambda: _a().paint(0, 0, (1, 2, 3))), _raises(lambda: _a().paint(0, 0, (1, 2, 3, 256))), _raises(lambda: _a().paint(0, 0, (1, 2, 3, -1))), _raises(lambda: _a().paint(0, 0, (1, 2, 3, True))), _raises(lambda: _a().paint(0, 0, (1, 2, 3, math.nan))))[1:6] == (True,) * 5),
    ("bad_canvas", lambda: (_a().flatten(), _raises(lambda: AlphaStack(0, 2)), _raises(lambda: AlphaStack(2, -2)), _raises(lambda: AlphaStack(2, True)))[1:4] == (True, True, True)),
    ("clear_layer", lambda: _run(lambda a: (a.paint(0, 0, (9, 9, 9, 255)), a.push_layer(), a.paint(1, 1, (1, 1, 1, 255)), a.clear(), a.pixel(1, 1))[4]) == (0, 0, 0, 0)),
    ("perf_100k", lambda: _under(_bench, 1.0)),]


@pytest.mark.parametrize("name,check", CASES, ids=[c[0] for c in CASES])
def test_spec(name, check):
    assert check() is True
