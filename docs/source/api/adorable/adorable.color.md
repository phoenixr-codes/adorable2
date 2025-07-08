# {py:mod}`adorable.color`

```{py:module} adorable.color
```

```{autodoc2-docstring} adorable.color
:allowtitles:
```

## Module Contents

### Classes

````{list-table}
:class: autosummary longtable
:align: left

* - {py:obj}`Color <adorable.color.Color>`
  -
* - {py:obj}`ColorBasic <adorable.color.ColorBasic>`
  -
* - {py:obj}`ColorExtended <adorable.color.ColorExtended>`
  -
* - {py:obj}`ColorRGB <adorable.color.ColorRGB>`
  -
````

### Functions

````{list-table}
:class: autosummary longtable
:align: left

* - {py:obj}`_supported_colorspace <adorable.color._supported_colorspace>`
  - ```{autodoc2-docstring} adorable.color._supported_colorspace
    :summary:
    ```
* - {py:obj}`from_rgb <adorable.color.from_rgb>`
  - ```{autodoc2-docstring} adorable.color.from_rgb
    :summary:
    ```
````

### Data

````{list-table}
:class: autosummary longtable
:align: left

* - {py:obj}`enforced_color_class <adorable.color.enforced_color_class>`
  - ```{autodoc2-docstring} adorable.color.enforced_color_class
    :summary:
    ```
````

### API

````{py:data} enforced_color_class
:canonical: adorable.color.enforced_color_class
:type: type[adorable.color.Color] | None
:value: >
   None

```{autodoc2-docstring} adorable.color.enforced_color_class
```

````

`````{py:class} Color
:canonical: adorable.color.Color

Bases: {py:obj}`adorable.ansi.AnsiBase`, {py:obj}`abc.ABC`

````{py:attribute} _value_fg
:canonical: adorable.color.Color._value_fg
:type: adorable.color.Color.T | None
:value: >
   None

```{autodoc2-docstring} adorable.color.Color._value_fg
```

````

````{py:attribute} _value_bg
:canonical: adorable.color.Color._value_bg
:type: adorable.color.Color.T | None
:value: >
   None

```{autodoc2-docstring} adorable.color.Color._value_bg
```

````

````{py:method} is_supported(stream: typing.IO | None = None) -> bool
:canonical: adorable.color.Color.is_supported
:classmethod:

```{autodoc2-docstring} adorable.color.Color.is_supported
```

````

````{py:method} supersedes(other: type[adorable.color.Color]) -> bool
:canonical: adorable.color.Color.supersedes
:abstractmethod:
:classmethod:

```{autodoc2-docstring} adorable.color.Color.supersedes
```

````

````{py:method} fg() -> typing.Self
:canonical: adorable.color.Color.fg
:abstractmethod:

```{autodoc2-docstring} adorable.color.Color.fg
```

````

````{py:method} bg() -> typing.Self
:canonical: adorable.color.Color.bg
:abstractmethod:

```{autodoc2-docstring} adorable.color.Color.bg
```

````

````{py:method} on(background_color: adorable.color.Color) -> adorable.ansi.AnsiBase
:canonical: adorable.color.Color.on

```{autodoc2-docstring} adorable.color.Color.on
```

````

````{py:method} _from_rgb(r: int, g: int, b: int) -> typing.Self
:canonical: adorable.color.Color._from_rgb
:abstractmethod:
:classmethod:

```{autodoc2-docstring} adorable.color.Color._from_rgb
```

````

````{py:method} from_rgb(rgb: adorable.color.RGB) -> typing.Self
:canonical: adorable.color.Color.from_rgb
:classmethod:

```{autodoc2-docstring} adorable.color.Color.from_rgb
```

````

````{py:method} __add__(other: adorable.ansi.AnsiBase) -> adorable.ansi.AnsiBase
:canonical: adorable.color.Color.__add__

```{autodoc2-docstring} adorable.color.Color.__add__
```

````

`````

`````{py:class} ColorBasic(value: int)
:canonical: adorable.color.ColorBasic

Bases: {py:obj}`adorable.color.Color`\[{py:obj}`int`\]

````{py:method} bg() -> typing.Self
:canonical: adorable.color.ColorBasic.bg

```{autodoc2-docstring} adorable.color.ColorBasic.bg
```

````

````{py:method} fg() -> typing.Self
:canonical: adorable.color.ColorBasic.fg

```{autodoc2-docstring} adorable.color.ColorBasic.fg
```

````

````{py:method} activate() -> set[str]
:canonical: adorable.color.ColorBasic.activate

```{autodoc2-docstring} adorable.color.ColorBasic.activate
```

````

````{py:method} deactivate() -> set[str]
:canonical: adorable.color.ColorBasic.deactivate

```{autodoc2-docstring} adorable.color.ColorBasic.deactivate
```

````

````{py:method} supersedes(other: type[adorable.color.Color]) -> bool
:canonical: adorable.color.ColorBasic.supersedes
:classmethod:

```{autodoc2-docstring} adorable.color.ColorBasic.supersedes
```

````

````{py:method} _from_rgb(r: int, g: int, b: int) -> typing.Self
:canonical: adorable.color.ColorBasic._from_rgb
:classmethod:

```{autodoc2-docstring} adorable.color.ColorBasic._from_rgb
```

````

`````

`````{py:class} ColorExtended
:canonical: adorable.color.ColorExtended

Bases: {py:obj}`adorable.color.Color`

````{py:method} supersedes(other: type[adorable.color.Color]) -> bool
:canonical: adorable.color.ColorExtended.supersedes
:classmethod:

```{autodoc2-docstring} adorable.color.ColorExtended.supersedes
```

````

````{py:method} _from_rgb(r: int, g: int, b: int) -> typing.Self
:canonical: adorable.color.ColorExtended._from_rgb
:classmethod:

```{autodoc2-docstring} adorable.color.ColorExtended._from_rgb
```

````

`````

`````{py:class} ColorRGB
:canonical: adorable.color.ColorRGB

Bases: {py:obj}`adorable.color.Color`

````{py:method} supersedes(other: type[adorable.color.Color]) -> bool
:canonical: adorable.color.ColorRGB.supersedes
:classmethod:

```{autodoc2-docstring} adorable.color.ColorRGB.supersedes
```

````

`````

````{py:function} _supported_colorspace(stream: typing.IO) -> type[adorable.color.Color]
:canonical: adorable.color._supported_colorspace

```{autodoc2-docstring} adorable.color._supported_colorspace
```
````

````{py:function} from_rgb(rgb: adorable.color.RGB) -> adorable.color.Color
:canonical: adorable.color.from_rgb

```{autodoc2-docstring} adorable.color.from_rgb
```
````
