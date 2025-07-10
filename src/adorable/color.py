"""Classes and utilities related to ANSI colors specifically."""

import sys
from abc import ABC, abstractmethod
from typing import IO, Self, override
from math import sqrt
from . import ansi, _color_space
from .ansi import AnsiBase
from attrs import define

type RGB = tuple[int, int, int] | int

enforced_color_class: type["Color"] | None = None


@define(hash=True, eq=True, slots=True)
class _RGBTuple:
    r: int
    g: int
    b: int

class Color[T](AnsiBase, ABC):
    _value_fg: T | None
    _value_bg: T | None

    @override
    @classmethod
    def is_supported(cls, stream: IO | None = None) -> bool:
        if not super().is_supported(stream=stream):
            return False
        return _supported_colorspace(stream or sys.stdout).supersedes(cls)

    @classmethod
    @abstractmethod
    def supersedes(cls, other: type["Color"]) -> bool: ...

    @abstractmethod
    def fg(self) -> Self: ...

    @abstractmethod
    def bg(self) -> Self: ...

    def on(self, background_color: "Color") -> AnsiBase:
        return self.fg() + background_color.bg()

    @classmethod
    @abstractmethod
    def _from_rgb(cls, r: int, g: int, b: int) -> Self:
        ...

    @classmethod
    def from_rgb(cls, rgb: RGB) -> Self:
        if isinstance(rgb, int):
            r = (rgb >> 16) & 0xFF
            g = (rgb >> 8) & 0xFF
            b = rgb & 0xFF
        else:
            r = rgb[0]
            g = rgb[1]
            b = rgb[2]
        return cls._from_rgb(r, g, b)

    @override
    def __add__(self, other: AnsiBase) -> AnsiBase:
        return ansi.empty() + self + other

@define(init=False)
class ColorBasic(Color[int]):
    _value_fg: int | None
    _value_bg: int | None

    def __init__(self, value: int):
        self.__attrs_init__(value_fg=value + 30, value_bg=None)

    @override
    def bg(self) -> Self:
        if self._value_bg is None:
            assert isinstance(self._value_fg, int)
            self._value_bg = self._value_fg + 10
            self._value_fg = None
        assert self._value_fg is None
        return self

    @override
    def fg(self) -> Self:
        if self._value_fg is None:
            assert isinstance(self._value_bg, int)
            self._value_fg = self._value_bg - 10
            self._value_bg = None
        assert self._value_bg is None
        return self

    @override
    def activate(self) -> set[str]:
        res = set()
        if (value := self._value_fg) is not None:
            res.add(f"\x1b[{value}m")
        if (value := self._value_bg) is not None:
            res.add(f"\x1b[{value}m")
        return res

    @override
    def deactivate(self) -> set[str]:
        return {"\x1b[0m"}

    @override
    @classmethod
    def supersedes(cls, other: type[Color]) -> bool:
        if other == ColorBasic:
            return True
        if other == ColorExtended:
            return False
        if other == ColorRGB:
            return False
        raise RuntimeError(f"unknown class {other!r}")

    @override
    @classmethod
    def _from_rgb(cls, r: int, g: int, b: int) -> Self:
        (_distance, (_rgb, id)) = min((
            (sqrt((r - color[0][0])**2 + (g - color[0][1])**2 + (b - color[0][2])**2), color)
            for color in _color_space.basic),
            key=lambda distance: distance[0])
        return cls(id)

@define(init=False)
class ColorExtended(Color):
    _value_fg: int | None
    _value_bg: int | None

    def __init__(self, value: int):
        self.__attrs_init__(value_fg=value, value_bg=None)

    @override
    @classmethod
    def supersedes(cls, other: type[Color]) -> bool:
        if other == ColorBasic:
            return True
        if other == ColorExtended:
            return True
        if other == ColorRGB:
            return False
        raise RuntimeError(f"unknown class {other!r}")

    @override
    def bg(self) -> Self:
        if self._value_bg is None:
            self._value_bg = self._value_fg
            self._value_fg = None
        assert self._value_fg is None
        return self

    @override
    def fg(self) -> Self:
        if self._value_fg is None:
            self._value_fg = self._value_bg
            self._value_bg = None
        assert self._value_bg is None
        return self

    @override
    def activate(self) -> set[str]:
        res = set()
        if (value := self._value_fg) is not None:
            res.add(f"\x1b[38;5;{self._value_fg}m")
        if (value := self._value_bg) is not None:
            res.add(f"\x1b[48;5;{self._value_bg}m")
        return res

    @override
    def deactivate(self) -> set[str]:
        return {"\x1b[0m"}

    @override
    @classmethod
    def _from_rgb(cls, r: int, g: int, b: int) -> Self:
        (_distance, (_rgb, id)) = min((
            (sqrt((r - color[0][0])**2 + (g - color[0][1])**2 + (b - color[0][2])**2), color)
            for color in _color_space.extended),
            key=lambda distance: distance[0])
        return cls(id)


@define(init=False)
class ColorRGB(Color):
    _value_fg: _RGBTuple | None
    _value_bg: _RGBTuple | None
    
    def __init__(self, r: int, g: int, b: int):
        self.__attrs_init__(value_fg=_RGBTuple(r, g, b), value_bg=None)

    @override
    @classmethod
    def supersedes(cls, other: type[Color]) -> bool:
        if other == ColorBasic:
            return True
        if other == ColorExtended:
            return True
        if other == ColorRGB:
            return True
        raise RuntimeError(f"unknown class {other!r}")

    @override
    def bg(self) -> Self:
        if self._value_bg is None:
            self._value_bg = self._value_fg
            self._value_fg = None
        assert self._value_fg is None
        return self

    @override
    def fg(self) -> Self:
        if self._value_fg is None:
            self._value_fg = self._value_bg
            self._value_bg = None
        assert self._value_bg is None
        return self

    @override
    def activate(self) -> set[str]:
        res = set()
        if (value := self._value_fg) is not None:
            res.add(f"\x1b[38;2;{value.r};{value.g};{value.b}m")
        if (value := self._value_bg) is not None:
            res.add(f"\x1b[48;2;{value.r};{value.g};{value.b}m")
        return res

    @override
    def deactivate(self) -> set[str]:
        return {"\x1b[0m"}

    @override
    @classmethod
    def _from_rgb(cls, r: int, g: int, b: int) -> Self:
        return cls(r, g, b)


def _supported_colorspace(stream: IO) -> type[Color]:
    if enforced_color_class is not None:
        return enforced_color_class
    return ColorRGB

def from_rgb(rgb: RGB) -> Color:
    # TODO: links in doc don't work yet
    """
    Initializes a color from an RGB value.

    This function guesses the largest color space that is supported. If you
    want to manually choose the color space, use
    {py:meth}`adorable.ColorBasic.from_rgb`,
    {py:meth}`adorable.ColorExtended.from_rgb` or
    {py:meth}`adorable.ColorRGB.from_rgb`.

    # Examples

    ```python3
    from adorable import color

    red = color.from_rgb((255, 0, 0))
    print(f"This is {red:important}!")

    green = color.from_rgb(0x00FF00)
    print(f"This is {green:good}!")
    ```
    """
    return _supported_colorspace(sys.stdout).from_rgb(rgb)
