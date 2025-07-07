"""Tests for guessing the correct ANSI (color) system."""

from adorable import color, style

from . import env


def test_nocolor_env() -> None:
    with env({"NOCOLOR": "1"}, isolated=True):
        assert not color.ColorBasic.is_supported()
        assert not color.ColorExtended.is_supported()
        assert not color.ColorRGB.is_supported()
        assert not style.Style.is_supported()
