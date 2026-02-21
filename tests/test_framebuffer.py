import numpy as np

from panelsim.color import Color
from panelsim.framebuffer import FrameBuffer


def test_framebufer_init() -> None:
    fb = FrameBuffer(16, 8)

    assert fb.buffer.shape == (8, 16, 3)
    assert np.all(fb.buffer == 0)


def test_fill() -> None:
    fb = FrameBuffer(4, 4)

    fb.fill(Color(0, 255, 0))

    assert np.all(fb.buffer[:, :, 0] == 0)
    assert np.all(fb.buffer[:, :, 1] == 255)
    assert np.all(fb.buffer[:, :, 2] == 0)


def test_set_pixel_within_bounds() -> None:
    fb = FrameBuffer(4, 4)

    fb.set_pixel(1, 2, Color(0, 255, 0))

    assert tuple(fb.buffer[2, 1]) == (0, 255, 0)


def test_set_pixel_out_of_bounds() -> None:
    fb = FrameBuffer(4, 4)

    fb.set_pixel(5, 2, Color(0, 255, 0))

    assert fb.buffer.sum() == 0


def test_copy_is_deep() -> None:
    fb = FrameBuffer(2, 2)

    fb.fill(Color(0, 255, 0))

    new_fb = fb.copy()

    new_fb.set_pixel(0, 0, Color(255, 0, 0))

    assert tuple(fb.buffer[0, 0]) == (0, 255, 0)
