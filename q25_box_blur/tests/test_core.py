import math
import time

import pytest

import q25_box_blur
from q25_box_blur import BoxBlur

def _raises(fn, exc=ValueError):
    try:
        fn()
    except exc:
        return True
    return False


_GRID = [1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 9.0]


def _b():
    return BoxBlur(3, 3, _GRID)


def _run(fn):
    return fn(_b())


def _under(fn, limit):
    t = time.perf_counter()
    fn()
    return time.perf_counter() - t < limit


def _bench():
    grid = [float((i * 13) % 97) for i in range(300 * 300)]
    blur = BoxBlur(300, 300, grid)
    for _ in range(3):
        blur.blur(5)
    for i in range(3000):
        blur.mean(i % 300, (i * 7) % 300, 4)


CASES = [
    ("integral_corner", lambda: _b().integral()[3][3] == 45.0 and _b().integral()[0][0] == 0.0),
    ("integral_cell", lambda: _b().integral()[1][1] == 1.0),
    ("integral_block", lambda: _b().integral()[2][2] == 12.0),
    ("rect_full", lambda: _b().rect_sum(0, 0, 2, 2) == 45.0),
    ("rect_single", lambda: _b().rect_sum(1, 1, 1, 1) == 5.0),
    ("rect_block", lambda: _b().rect_sum(0, 0, 1, 1) == 12.0),
    ("mean_center", lambda: _b().mean(1, 1, 1) == 5.0),
    ("mean_corner", lambda: _b().mean(0, 0, 1) == 3.0),
    ("mean_clip", lambda: _b().mean(2, 2, 50) == 5.0),
    ("blur_zero", lambda: _b().blur(0) == [1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 9.0]),
    ("blur_one", lambda: _b().blur(1)[0] == 3.0 and _b().blur(1)[4] == 5.0 and len(_b().blur(1)) == 9),
    ("blur_big", lambda: _b().blur(3) == [5.0] * 9),
    ("bad_radius", lambda: (_b().mean(1, 1, 1), _raises(lambda: _b().mean(1, 1, -1)), _raises(lambda: _b().mean(1, 1, True)), _raises(lambda: _b().mean(1, 1, math.nan)), _raises(lambda: _b().blur(-2)))[1:5] == (True,) * 4),
    ("bad_inputs", lambda: (_b().mean(1, 1, 1), _raises(lambda: BoxBlur(0, 3, [])), _raises(lambda: BoxBlur(3, True, _GRID)), _raises(lambda: BoxBlur(3, 3, [1.0] * 8)), _raises(lambda: BoxBlur(3, 3, [1.0] * 8 + [math.nan])), _raises(lambda: BoxBlur(3, -3, _GRID)), _raises(lambda: BoxBlur(3, 3, [1.0] * 8 + [math.inf])), _raises(lambda: BoxBlur(3, 3, [1.0] * 8 + [True])), _raises(lambda: _b().rect_sum(0, 0, 3, 3)), _raises(lambda: _b().rect_sum(2, 2, 1, 1)), _raises(lambda: _b().rect_sum(True, 0, 0, 0)))[1:11] == (True,) * 10),
    ("perf_blur", lambda: _under(_bench, 1.5)),]


@pytest.mark.parametrize("name,check", CASES, ids=[c[0] for c in CASES])
def test_spec(name, check):
    assert check() is True
