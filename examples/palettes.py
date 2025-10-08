from adorable import color
from adorable.palettes import (
    catppuccin_frappe,
    catppuccin_latte,
    catppuccin_macchiato,
    catppuccin_mocha,
    nord,
    web,
)

block = " " * 2

for palette in [
    catppuccin_latte,
    catppuccin_frappe,
    catppuccin_macchiato,
    catppuccin_mocha,
    nord,
    web,
]:
    for name, rgb in palette.items():
        c = color.from_rgb(rgb)
        print(f"{c.bg():{block}} {c:{name}}")
    print()
