"""Classes and utilities related to ANSI escape sequences."""

import os
import sys
from abc import ABC, abstractmethod
from typing import IO, Self, override

from attrs import define, field


@define
class AnsiBase(ABC):
    def __format__(self, format_spec: str):
        return f"{self.begin}{format_spec}{self.end}"

    @abstractmethod
    def activate(self) -> set[str]: ...

    @abstractmethod
    def deactivate(self) -> set[str]: ...

    def __add__(self, other: "AnsiBase") -> "AnsiBase":
        return empty() + self + other

    @property
    def begin(self) -> str:
        return "".join(self.activate())

    @property
    def end(self) -> str:
        return "".join(self.deactivate())

    @classmethod
    def is_supported(cls, stream: IO | None = None) -> bool:
        possible_stream: IO = stream or sys.stdout

        # Check for environment variables
        if os.getenv("NO_COLOR"):
            return False

        # Check if stream is a terminal
        if not possible_stream.isatty():
            return False

        # TODO: more checks
        return True


@define
class Ansi(AnsiBase):
    _children: list[AnsiBase] = field(init=False, factory=list)

    @override
    def activate(self) -> set[str]:
        res = set()
        for child in self._children:
            res.update(child.activate())
        return res

    @override
    def deactivate(self) -> set[str]:
        res = set()
        for child in self._children:
            res.update(child.deactivate())
        return res

    @override
    def __add__(self, other: AnsiBase) -> AnsiBase:
        self._children.append(other)
        return self


def empty() -> Ansi:
    return Ansi()
