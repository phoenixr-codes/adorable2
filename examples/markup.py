from adorable.color import ColorBasic, ColorExtended, ColorRGB, ColorSystem
from adorable.common import BLACK, BOLD, RED, YELLOW

print(f"Hello {RED:dangerous} world")
print(f"Hello {BLACK.bg():dark} world")
print(f"Hello {YELLOW.on(BLACK):cautious} world")
print(f"Hello {ColorBasic.from_rgb((0, 255, 0)):successful} world")
print(f"Hello {ColorSystem.from_rgb('#e80b0b'):lovely} world")
print(f"Hello {ColorExtended.from_rgb((255, 0, 255)):interesting} world")
print(f"Hello {BOLD:important} world")
print(f"Hello {ColorRGB.from_name('firebrick'):hot} world")

print(RED("Hello"))

awesome = RED + BLACK + BOLD
print(f"{awesome:Hello}")
