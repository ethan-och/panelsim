from panelsim.color import Color
from panelsim.matrix import LedMatrix


def test_matrix_dimensions() -> None:
    matrix = LedMatrix(10, 20)

    assert matrix.width == 10
    assert matrix.height == 20


def test_matrix_set_and_get_pixel() -> None:
    matrix = LedMatrix(8, 4)

    c = Color(255, 0, 0)

    matrix.set_pixel(0, 0, c)

    p = matrix.get_pixel(0, 0)

    assert p == c


def test_matrix_clear() -> None:
    matrix = LedMatrix(8, 4)

    matrix.fill(Color(255, 0, 0))

    matrix.clear()

    assert matrix.frame.sum() == 0
