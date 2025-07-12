"""Tests for guessing the correct ANSI (color) system."""

from adorable import color, style
import sys
from . import env

# TODO: what happens if both NO_COLOR and FORCE_COLOR are set?
# TODO: tests with mixed env vars

def test_no_color_env() -> None:
    with env({"NO_COLOR": "1"}, isolated=True):
        assert color.Colorless.is_supported()
        assert not color.ColorBasic.is_supported()
        assert not color.ColorExtended.is_supported()
        assert not color.ColorRGB.is_supported()
        assert not style.Style.is_supported()
        assert color._supported_colorspace(sys.stdout) == color.Colorless
    
def test_force_color_env() -> None:
    with env({"FORCE_COLOR": "true"}, isolated=True):
        assert color.Colorless.is_supported()
        assert color.ColorBasic.is_supported()
        assert not color.ColorExtended.is_supported()
        assert not color.ColorRGB.is_supported()
        assert style.Style.is_supported()
        assert color._supported_colorspace(sys.stdout) == color.ColorBasic

    with env({"FORCE_COLOR": "false"}, isolated=True):
        assert color.Colorless.is_supported()
        assert not color.ColorBasic.is_supported()
        assert not color.ColorExtended.is_supported()
        assert not color.ColorRGB.is_supported()
        assert not style.Style.is_supported()
        assert color._supported_colorspace(sys.stdout) == color.Colorless

    with env({"FORCE_COLOR": ""}, isolated=True):
        assert color.Colorless.is_supported()
        assert color.ColorBasic.is_supported()
        assert not color.ColorExtended.is_supported()
        assert not color.ColorRGB.is_supported()
        assert style.Style.is_supported()
        assert color._supported_colorspace(sys.stdout) == color.ColorBasic

    with env({"FORCE_COLOR": "0"}, isolated=True):
        assert color.Colorless.is_supported()
        assert not color.ColorBasic.is_supported()
        assert not color.ColorExtended.is_supported()
        assert not color.ColorRGB.is_supported()
        assert not style.Style.is_supported()
        assert color._supported_colorspace(sys.stdout) == color.Colorless

    with env({"FORCE_COLOR": "1"}, isolated=True):
        assert color.Colorless.is_supported()
        assert color.ColorBasic.is_supported()
        assert not color.ColorExtended.is_supported()
        assert not color.ColorRGB.is_supported()
        assert style.Style.is_supported()
        assert color._supported_colorspace(sys.stdout) == color.ColorBasic

    with env({"FORCE_COLOR": "2"}, isolated=True):
        assert color.Colorless.is_supported()
        assert color.ColorBasic.is_supported()
        assert color.ColorExtended.is_supported()
        assert not color.ColorRGB.is_supported()
        assert style.Style.is_supported()
        assert color._supported_colorspace(sys.stdout) == color.ColorExtended

    with env({"FORCE_COLOR": "3"}, isolated=True):
        assert color.Colorless.is_supported()
        assert color.ColorBasic.is_supported()
        assert color.ColorExtended.is_supported()
        assert color.ColorRGB.is_supported()
        assert style.Style.is_supported()
        assert color._supported_colorspace(sys.stdout) == color.ColorRGB

    for i in range(4, 10):
        with env({"FORCE_COLOR": f"{i}"}, isolated=True):
            assert color.Colorless.is_supported()
            assert color.ColorBasic.is_supported()
            assert color.ColorExtended.is_supported()
            assert color.ColorRGB.is_supported()
            assert style.Style.is_supported()
            assert color._supported_colorspace(sys.stdout) == color.ColorRGB

def test_clicolor_force_env() -> None:
    with env({"CLICOLOR_FORCE": "1"}, isolated=True):
        assert color.Colorless.is_supported()
        assert color.ColorBasic.is_supported()
        assert not color.ColorExtended.is_supported()
        assert not color.ColorRGB.is_supported()
        assert style.Style.is_supported()
        assert color._supported_colorspace(sys.stdout) == color.ColorBasic

    with env({"CLICOLOR_FORCE": "0"}, isolated=True):
        assert color.Colorless.is_supported()
        assert not color.ColorBasic.is_supported()
        assert not color.ColorExtended.is_supported()
        assert not color.ColorRGB.is_supported()
        assert not style.Style.is_supported()
        assert color._supported_colorspace(sys.stdout) == color.Colorless
