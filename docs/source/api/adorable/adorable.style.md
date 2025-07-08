# {py:mod}`adorable.style`

```{py:module} adorable.style
```

```{autodoc2-docstring} adorable.style
:allowtitles:
```

## Module Contents

### Classes

````{list-table}
:class: autosummary longtable
:align: left

* - {py:obj}`Style <adorable.style.Style>`
  -
````

### API

`````{py:class} Style(value: int)
:canonical: adorable.style.Style

Bases: {py:obj}`adorable.ansi.AnsiBase`

````{py:method} activate() -> set[str]
:canonical: adorable.style.Style.activate

```{autodoc2-docstring} adorable.style.Style.activate
```

````

````{py:method} deactivate() -> set[str]
:canonical: adorable.style.Style.deactivate

```{autodoc2-docstring} adorable.style.Style.deactivate
```

````

````{py:method} __add__(other: adorable.ansi.AnsiBase) -> adorable.ansi.AnsiBase
:canonical: adorable.style.Style.__add__

```{autodoc2-docstring} adorable.style.Style.__add__
```

````

````{py:method} bold() -> typing.Self
:canonical: adorable.style.Style.bold
:classmethod:

```{autodoc2-docstring} adorable.style.Style.bold
```

````

````{py:method} dimmed() -> typing.Self
:canonical: adorable.style.Style.dimmed
:classmethod:

```{autodoc2-docstring} adorable.style.Style.dimmed
```

````

````{py:method} italic() -> typing.Self
:canonical: adorable.style.Style.italic
:classmethod:

```{autodoc2-docstring} adorable.style.Style.italic
```

````

````{py:method} underline() -> typing.Self
:canonical: adorable.style.Style.underline
:classmethod:

```{autodoc2-docstring} adorable.style.Style.underline
```

````

````{py:method} blink() -> typing.Self
:canonical: adorable.style.Style.blink
:classmethod:

```{autodoc2-docstring} adorable.style.Style.blink
```

````

````{py:method} hidden() -> typing.Self
:canonical: adorable.style.Style.hidden
:classmethod:

```{autodoc2-docstring} adorable.style.Style.hidden
```

````

````{py:method} strike() -> typing.Self
:canonical: adorable.style.Style.strike
:classmethod:

```{autodoc2-docstring} adorable.style.Style.strike
```

````

`````
