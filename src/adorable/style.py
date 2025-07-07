from .ansi import AnsiBase
from . import ansi
from attrs import define, field
from typing import override, Self

class Style(AnsiBase):
    def __init__(self, value: int):
        self._value = value

    @override
    def activate(self) -> set[str]:
        return {f"\x1b[{self._value}m"}

    @override
    def deactivate(self) -> set[str]:
        return {"\x1b[0m"}

    @override
    def __add__(self, other: AnsiBase) -> AnsiBase:
        return ansi.empty() + self + other

    @classmethod
    def bold(cls) -> Self:
        return cls(1)

    @classmethod
    def dimmed(cls) -> Self:
        return cls(2)

    @classmethod
    def italic(cls) -> Self:
        return cls(3)

    @classmethod
    def underline(cls) -> Self:
        return cls(4)

    @classmethod
    def blink(cls) -> Self:
        return cls(5)

    @classmethod
    def hidden(cls) -> Self:
        return cls(8)

    @classmethod
    def strike(cls) -> Self:
        return cls(9)
