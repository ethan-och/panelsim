import math
import time

from panelsim.color import Color
from panelsim.matrix import LedMatrix
from panelsim.renderers.gui import GuiRenderer


def wave(matrix: LedMatrix, t: float) -> None:
    matrix.clear()

    for x in range(matrix.width):
        y = int((math.sin((x * 0.4) + (t * 2)) + 1) * 8)

        matrix.set_pixel(x, y, Color(x * 5, y * 10, 250).clamp())


MATRIX = LedMatrix(32, 16)
RENDERER = GuiRenderer(MATRIX)

while True:
    wave(MATRIX, time.time())
    RENDERER.render_frame()
