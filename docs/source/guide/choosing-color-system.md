# Choosing the right Color System

Different terminals support different kinds of color systems.

By default, Adorable tries its best to guess the color system with the most
amount of colors supported by the current user's terminal and preference.

```python
from adorable import color

white = color.from_name("white")
```

If you just need a few basic colors, you can use
{py:class}`powercli.color.ColorBasic` providing 8 different colors. In this case
avoid instantiating the color from an RGB value as the result may be inaccurate
and rather use one of the predefined constants in {py:mod}`powercli.common`:

```python
from adorable.common import *

print(f"{BLACK:black}")
print(f"{MAROON:maroon}")
print(f"{GREEN:green}")
print(f"{OLIVE:olive}")
print(f"{NAVY:navy}")
print(f"{PURPLE:purple}")
print(f"{TEAL:teal}")
print(f"{SILVER:silver}")
```
