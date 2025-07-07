from adorable import color

color.enforced_color_class = color.ColorBasic
print(color.ColorRGB.is_supported())
color.enforced_color_class = None
