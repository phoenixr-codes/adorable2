"""Collection of common ANSI styles."""

__all__ = ["BLACK", "RED", "GREEN", "YELLOW", "BLUE", "MAGENTA", "CYAN", "WHITE", "DEFAULT", "BOLD", "DIMMED", "ITALIC", "UNDERLINE", "BLINK", "HIDDEN", "STRIKE"]

from .color import ColorBasic
from .style import Style

BLACK = ColorBasic(0, None)
RED = ColorBasic(1, None)
GREEN = ColorBasic(2, None)
YELLOW = ColorBasic(3, None)
BLUE = ColorBasic(4, None)
MAGENTA = PURPLE = ColorBasic(5, None)
CYAN = ColorBasic(6, None)
WHITE = ColorBasic(7, None)
DEFAULT = ColorBasic(9, None)

BOLD = Style.bold()
DIMMED = Style.dimmed()
ITALIC = Style.italic()
UNDERLINE = Style.underline()
BLINK = Style.blink()
HIDDEN = Style.hidden()
STRIKE = Style.strike()
