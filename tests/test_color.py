"""Tests for colors."""

import pytest

from adorable.ansi import Ansi
from adorable.color import ColorBasic, ColorExtended, Colorless, ColorRGB, ColorSystem
from adorable.common import BLUE, BOLD, GREEN, RED


def test_rgb() -> None:
    assert (
        ColorBasic.from_rgb((255, 0, 0))
        == ColorBasic.from_rgb(0xFF0000)
        == ColorBasic.from_rgb("#FF0000")
        == ColorBasic.from_rgb("f00")
        == ColorBasic.from_name("red")
    )
    assert (
        ColorSystem.from_rgb((255, 0, 0))
        == ColorSystem.from_rgb(0xFF0000)
        == ColorSystem.from_rgb("#FF0000")
        == ColorSystem.from_rgb("f00")
        == ColorSystem.from_name("red")
    )
    assert (
        ColorExtended.from_rgb((255, 0, 0))
        == ColorExtended.from_rgb(0xFF0000)
        == ColorExtended.from_rgb("#FF0000")
        == ColorExtended.from_rgb("f00")
        == ColorExtended.from_name("red")
    )
    assert (
        ColorRGB.from_rgb((255, 0, 0))
        == ColorRGB.from_rgb(0xFF0000)
        == ColorRGB.from_rgb("#FF0000")
        == ColorRGB.from_rgb("f00")
        == ColorRGB.from_name("red")
    )


def test_add() -> None:
    assert RED + GREEN == RED.on(GREEN)
    assert isinstance(RED + BOLD, Ansi)
    assert isinstance(BOLD + RED, Ansi)
    assert isinstance(RED + BOLD + GREEN, Ansi)
    with pytest.raises(ValueError):
        RED + GREEN + BLUE
    with pytest.raises(ValueError):
        RED.on(GREEN).on(BLUE)


def test_colorless() -> None:
    color = Colorless.from_rgb((255, 0, 0))
    assert not color.has_fg
    assert not color.has_bg
