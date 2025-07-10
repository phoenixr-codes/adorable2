from adorable.common import *
from adorable.color import ColorBasic, ColorExtended

print(f"Hello {RED:dangerous} world")
print(f"Hello {BLACK.bg():dark} world")
print(f"Hello {YELLOW.on(BLACK):cautious} world")
print(f"Hello {ColorBasic.from_rgb((0, 255, 0)):successful} world")
print(f"Hello {ColorExtended.from_rgb((255, 0, 255)):interesting} world")
print(f"Hello {BOLD:important} world")

awesome = (RED + BLACK) + BOLD # FIXME
print(f"{awesome:Hello}")
