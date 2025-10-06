"""Tests for guessing the correct ANSI (color) system."""

import sys
from typing import IO

from adorable import color, style

from . import FakeTTY, env

output: IO = FakeTTY()


def test_no_color_env() -> None:
    with env({"NO_COLOR": "1"}, isolated=True):
        assert color.Colorless.is_supported(output)
        assert not color.ColorBasic.is_supported(output)
        assert not color.ColorSystem.is_supported(output)
        assert not color.ColorExtended.is_supported(output)
        assert not color.ColorRGB.is_supported(output)
        assert not style.Style.is_supported(output)
        assert color._supported_colorspace(sys.stdout) == color.Colorless

    with env({"NO_COLOR": "0"}, isolated=True):
        assert color.Colorless.is_supported(output)
        assert not color.ColorBasic.is_supported(output)
        assert not color.ColorSystem.is_supported(output)
        assert not color.ColorExtended.is_supported(output)
        assert not color.ColorRGB.is_supported(output)
        assert not style.Style.is_supported(output)
        assert color._supported_colorspace(sys.stdout) == color.Colorless


def test_adorable_color_env() -> None:
    with env({"ADORABLE_COLOR": "Colorless"}, isolated=True):
        assert color.Colorless.is_supported(output)
        assert not color.ColorBasic.is_supported(output)
        assert not color.ColorSystem.is_supported(output)
        assert not color.ColorExtended.is_supported(output)
        assert not color.ColorRGB.is_supported(output)

    with env({"ADORABLE_COLOR": "ColorBasic"}, isolated=True):
        assert color.Colorless.is_supported(output)
        assert color.ColorBasic.is_supported(output)
        assert not color.ColorSystem.is_supported(output)
        assert not color.ColorExtended.is_supported(output)
        assert not color.ColorRGB.is_supported(output)

    with env({"ADORABLE_COLOR": "ColorSystem"}, isolated=True):
        assert color.Colorless.is_supported(output)
        assert color.ColorBasic.is_supported(output)
        assert color.ColorSystem.is_supported(output)
        assert not color.ColorExtended.is_supported(output)
        assert not color.ColorRGB.is_supported(output)

    with env({"ADORABLE_COLOR": "ColorExtended"}, isolated=True):
        assert color.Colorless.is_supported(output)
        assert color.ColorBasic.is_supported(output)
        assert color.ColorSystem.is_supported(output)
        assert color.ColorExtended.is_supported(output)
        assert not color.ColorRGB.is_supported(output)

    with env({"ADORABLE_COLOR": "ColorRGB"}, isolated=True):
        assert color.Colorless.is_supported(output)
        assert color.ColorBasic.is_supported(output)
        assert color.ColorSystem.is_supported(output)
        assert color.ColorExtended.is_supported(output)
        assert color.ColorRGB.is_supported(output)


def test_force_color_env() -> None:
    with env({"FORCE_COLOR": "true"}, isolated=True):
        assert color.Colorless.is_supported(output)
        assert color.ColorBasic.is_supported(output)
        assert not color.ColorSystem.is_supported(output)
        assert not color.ColorExtended.is_supported(output)
        assert not color.ColorRGB.is_supported(output)
        assert style.Style.is_supported(output)
        assert color._supported_colorspace(output) == color.ColorBasic

    with env({"FORCE_COLOR": "false"}, isolated=True):
        assert color.Colorless.is_supported(output)
        assert not color.ColorBasic.is_supported(output)
        assert not color.ColorSystem.is_supported(output)
        assert not color.ColorExtended.is_supported(output)
        assert not color.ColorRGB.is_supported(output)
        assert not style.Style.is_supported(output)
        assert color._supported_colorspace(output) == color.Colorless

    with env({"FORCE_COLOR": ""}, isolated=True):
        assert color.Colorless.is_supported(output)
        assert color.ColorBasic.is_supported(output)
        assert not color.ColorSystem.is_supported(output)
        assert not color.ColorExtended.is_supported(output)
        assert not color.ColorRGB.is_supported(output)
        assert style.Style.is_supported(output)
        assert color._supported_colorspace(output) == color.ColorBasic

    with env({"FORCE_COLOR": "0"}, isolated=True):
        assert color.Colorless.is_supported(output)
        assert not color.ColorBasic.is_supported(output)
        assert not color.ColorSystem.is_supported(output)
        assert not color.ColorExtended.is_supported(output)
        assert not color.ColorRGB.is_supported(output)
        assert not style.Style.is_supported(output)
        assert color._supported_colorspace(output) == color.Colorless

    with env({"FORCE_COLOR": "1"}, isolated=True):
        assert color.Colorless.is_supported(output)
        assert color.ColorBasic.is_supported(output)
        assert not color.ColorSystem.is_supported(output)
        assert not color.ColorExtended.is_supported(output)
        assert not color.ColorRGB.is_supported(output)
        assert style.Style.is_supported(output)
        assert color._supported_colorspace(output) == color.ColorBasic

    with env({"FORCE_COLOR": "2"}, isolated=True):
        assert color.Colorless.is_supported(output)
        assert color.ColorBasic.is_supported(output)
        assert color.ColorSystem.is_supported(output)
        assert color.ColorExtended.is_supported(output)
        assert not color.ColorRGB.is_supported(output)
        assert style.Style.is_supported(output)
        assert color._supported_colorspace(output) == color.ColorExtended

    with env({"FORCE_COLOR": "3"}, isolated=True):
        assert color.Colorless.is_supported(output)
        assert color.ColorBasic.is_supported(output)
        assert color.ColorSystem.is_supported(output)
        assert color.ColorExtended.is_supported(output)
        assert color.ColorRGB.is_supported(output)
        assert style.Style.is_supported(output)
        assert color._supported_colorspace(output) == color.ColorRGB

    for i in range(4, 10):
        with env({"FORCE_COLOR": f"{i}"}, isolated=True):
            assert color.Colorless.is_supported(output)
            assert color.ColorBasic.is_supported(output)
            assert color.ColorSystem.is_supported(output)
            assert color.ColorExtended.is_supported(output)
            assert color.ColorRGB.is_supported(output)
            assert style.Style.is_supported(output)
            assert color._supported_colorspace(output) == color.ColorRGB


def test_no_color_and_force_color() -> None:
    with env({"NO_COLOR": "1", "FORCE_COLOR": "3"}, isolated=True):
        assert color.Colorless.is_supported(output)
        assert not color.ColorBasic.is_supported(output)
        assert not color.ColorSystem.is_supported(output)
        assert not color.ColorExtended.is_supported(output)
        assert not color.ColorRGB.is_supported(output)
        assert not style.Style.is_supported(output)
        assert color._supported_colorspace(sys.stdout) == color.Colorless

    with env({"NO_COLOR": "", "FORCE_COLOR": "3"}, isolated=True):
        assert color.Colorless.is_supported(output)
        assert color.ColorBasic.is_supported(output)
        assert color.ColorSystem.is_supported(output)
        assert color.ColorExtended.is_supported(output)
        assert color.ColorRGB.is_supported(output)
        assert style.Style.is_supported(output)
        assert color._supported_colorspace(sys.stdout) == color.ColorRGB


def test_clicolor_force_env() -> None:
    with env({"CLICOLOR_FORCE": "1"}, isolated=True):
        assert color.Colorless.is_supported(output)
        assert color.ColorBasic.is_supported(output)
        assert not color.ColorSystem.is_supported(output)
        assert not color.ColorExtended.is_supported(output)
        assert not color.ColorRGB.is_supported(output)
        assert style.Style.is_supported(output)
        assert color._supported_colorspace(output) == color.ColorBasic

    with env({"CLICOLOR_FORCE": "0"}, isolated=True):
        assert color.Colorless.is_supported(output)
        assert not color.ColorBasic.is_supported(output)
        assert not color.ColorExtended.is_supported(output)
        assert not color.ColorRGB.is_supported(output)
        assert not style.Style.is_supported(output)
        assert color._supported_colorspace(output) == color.Colorless
