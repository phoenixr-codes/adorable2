"""Collection of common ANSI styles."""

__all__ = ["BLACK", "RED", "GREEN", "YELLOW", "BLUE", "MAGENTA", "CYAN", "WHITE", "DEFAULT", "BOLD", "DIMMED", "ITALIC", "UNDERLINE", "BLINK", "HIDDEN", "STRIKE"]

from .color import ColorBasic
from .style import Style

BLACK = ColorBasic(0)
RED = ColorBasic(1)
GREEN = ColorBasic(2)
YELLOW = ColorBasic(3)
BLUE = ColorBasic(4)
MAGENTA = PURPLE = ColorBasic(5)
CYAN = ColorBasic(6)
WHITE = ColorBasic(7)
DEFAULT = ColorBasic(9)

BOLD = Style.bold()
DIMMED = Style.dimmed()
ITALIC = Style.italic()
UNDERLINE = Style.underline()
BLINK = Style.blink()
HIDDEN = Style.hidden()
STRIKE = Style.strike()
