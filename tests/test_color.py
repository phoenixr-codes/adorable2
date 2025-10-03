"""Tests for colors."""

from adorable.ansi import Ansi
from adorable.color import ColorBasic, ColorExtended, ColorRGB
from adorable.common import *
from adorable import palettes
import pytest

def test_rgb() -> None:
    assert ColorBasic.from_rgb((255, 0, 0)) == ColorBasic.from_rgb(0xFF0000)
    assert ColorExtended.from_rgb((255, 0, 0)) == ColorExtended.from_rgb(0xFF0000)
    assert ColorRGB.from_rgb((255, 0, 0)) == ColorRGB.from_rgb(0xFF0000)

def test_add() -> None:
    assert RED + GREEN == RED.on(GREEN)
    assert isinstance(RED + BOLD, Ansi)
    assert isinstance(BOLD + RED, Ansi)
    assert isinstance(RED + BOLD + GREEN, Ansi)
    with pytest.raises(ValueError):
        RED + GREEN + BLUE
    with pytest.raises(ValueError):
        RED.on(GREEN).on(BLUE)
