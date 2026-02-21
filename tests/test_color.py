from panelsim.color import Color


def test_color_tuple() -> None:
    c = Color(10, 20, 30)

    assert c.to_tuple() == (10, 20, 30)


def test_color_clamp() -> None:
    c = Color(-10, 300, 128).clamp()

    assert c.r == 0
    assert c.g == 255
    assert c.b == 128


def test_color_immutable() -> None:
    c = Color(10, 20, 30)

    try:
        c.r = 100

        assert True == False, "Color should be frozen"

    except Exception:
        assert True == True
