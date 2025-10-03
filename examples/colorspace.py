from adorable import color
from adorable._color_space import basic, system

color.enforced_color_class = color.ColorBasic
assert not color.ColorRGB.is_supported()
color.enforced_color_class = None

for (clr, code) in basic:
    print(f"{color.ColorBasic(code, None):{clr}}")

for (clr, code) in system:
    print(f"{color.ColorSystem(code, None):{clr}}")
