"""Tests for colors."""

from adorable.color import ColorBasic, ColorExtended, ColorRGB

def test_rgb() -> None:
    assert ColorBasic.from_rgb((255, 0, 0))._value_fg == ColorBasic.from_rgb(0xFF0000)._value_fg
    assert ColorExtended.from_rgb((255, 0, 0))._value_fg == ColorExtended.from_rgb(0xFF0000)._value_fg
    assert ColorRGB.from_rgb((255, 0, 0))._value_fg == ColorRGB.from_rgb(0xFF0000)._value_fg
