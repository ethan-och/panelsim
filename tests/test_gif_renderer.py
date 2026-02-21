import pathlib

from panelsim.color import Color
from panelsim.matrix import LedMatrix
from panelsim.renderers.gif import GifRenderer


def test_gif_capture_frame() -> None:
    matrix = LedMatrix(4, 4)
    renderer = GifRenderer(matrix, "test.gif")

    matrix.fill(Color(255, 0, 0))

    renderer.capture_frame()

    assert len(renderer.frames) == 1


def test_gif_multiple_frames() -> None:
    matrix = LedMatrix(4, 4)
    renderer = GifRenderer(matrix, "test.gif")

    matrix.fill(Color(255, 0, 0))

    for i in range(30):
        matrix.fill(Color(i, 0, 0))
        renderer.capture_frame()

    assert len(renderer.frames) == 30


def test_gif_save(tmp_path: pathlib.Path) -> None:
    output = tmp_path / "test.gif"
    matrix = LedMatrix(4, 4)
    renderer = GifRenderer(matrix, str(output))

    matrix.fill(Color(255, 0, 0))

    renderer.capture_frame()

    renderer.render_frame(fps=30)

    assert output.exists()
    assert output.stat().st_size > 0
