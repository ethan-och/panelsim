import math

from panelsim.color import Color
from panelsim.matrix import LedMatrix
from panelsim.renderers.gif import GifRenderer


def wave(matrix: LedMatrix, t: int) -> None:
    matrix.clear()

    for x in range(matrix.width):
        y = int((math.sin((x * 0.4) + t) + 1) * 8)

        matrix.set_pixel(x, y, Color(x * 5, y * 10, 250).clamp())


MATRIX = LedMatrix(32, 16)
RENDERER = GifRenderer(MATRIX, "output.gif")

for t in range(60):
    wave(MATRIX, t)
    RENDERER.capture_frame()

RENDERER.render_frame(fps=30)
