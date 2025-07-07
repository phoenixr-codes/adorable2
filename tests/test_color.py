"""Tests for colors."""

from adorable.color import ColorBasic

def test_rgb() -> None:
    assert ColorBasic.from_rgb((255, 0, 0))._value_fg == ColorBasic.from_rgb(0xFF0000)._value_fg
