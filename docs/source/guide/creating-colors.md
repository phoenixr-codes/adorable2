# Creating Colors

There are many methods to create colors, many being syntactic sugar for RGB
syntax.

```python
from powercli import color

white = color.from_rgb("#ff0000")
white = color.from_rgb("#f00")
white = color.from_rgb("ff0000")
white = color.from_rgb("f00")
white = color.from_rgb((255, 0, 0))
white = color.from_rgb(0xFF0000)
```

Using [web colors][web colors] is also supported:

```python
from powercli import color

white = color.from_name("white")
```

If you have a different color system than RGB, you need to convert it. In this
case you might find the [colorsys][colorsys] module of Python's standard library
useful.

```python
import colorsys
from powercli import color

def convert_rgb(rgb: tuple[int, int, int]) -> tuple[int, int, int]:
    (r, g, b) = rgb
    return (round(r * 255), round(g * 255), round(b * 255))

red = color.from_rgb(convert_rgb(colorsys.hsv_to_rgb(1.0, 0.0, 0.0)))
```

[colorsys]: https://docs.python.org/3/library/colorsys.html
[web colors]: https://www.w3.org/TR/css3-color/#svg-color
