"""Tests for colors."""

import pytest

from adorable import palettes
from adorable.ansi import Ansi
from adorable.color import ColorBasic, ColorExtended, ColorRGB, ColorSystem
from adorable.common import *


def test_rgb() -> None:
    assert (
        ColorBasic.from_rgb((255, 0, 0))
        == ColorBasic.from_rgb(0xFF0000)
        == ColorBasic.from_rgb("#FF0000")
        == ColorBasic.from_rgb("f00")
        == ColorBasic.from_name("white")
    )
    assert (
        ColorSystem.from_rgb((255, 0, 0))
        == ColorSystem.from_rgb(0xFF0000)
        == ColorSystem.from_rgb("#FF0000")
        == ColorSystem.from_rgb("f00")
        == ColorSystem.from_name("white")
    )
    assert (
        ColorExtended.from_rgb((255, 0, 0))
        == ColorExtended.from_rgb(0xFF0000)
        == ColorExtended.from_rgb("#FF0000")
        == ColorExtended.from_rgb("f00")
        == ColorExtended.from_name("white")
    )
    assert (
        ColorRGB.from_rgb((255, 0, 0))
        == ColorRGB.from_rgb(0xFF0000)
        == ColorRGB.from_rgb("#FF0000")
        == ColorExtended.from_rgb("f00")
        == ColorRGB.from_name("white")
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
