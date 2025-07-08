# {py:mod}`adorable.ansi`

```{py:module} adorable.ansi
```

```{autodoc2-docstring} adorable.ansi
:allowtitles:
```

## Module Contents

### Classes

````{list-table}
:class: autosummary longtable
:align: left

* - {py:obj}`AnsiBase <adorable.ansi.AnsiBase>`
  -
* - {py:obj}`Ansi <adorable.ansi.Ansi>`
  -
````

### Functions

````{list-table}
:class: autosummary longtable
:align: left

* - {py:obj}`empty <adorable.ansi.empty>`
  - ```{autodoc2-docstring} adorable.ansi.empty
    :summary:
    ```
````

### API

`````{py:class} AnsiBase
:canonical: adorable.ansi.AnsiBase

Bases: {py:obj}`abc.ABC`

````{py:method} __format__(format_spec: str)
:canonical: adorable.ansi.AnsiBase.__format__

````

````{py:method} activate() -> set[str]
:canonical: adorable.ansi.AnsiBase.activate
:abstractmethod:

```{autodoc2-docstring} adorable.ansi.AnsiBase.activate
```

````

````{py:method} deactivate() -> set[str]
:canonical: adorable.ansi.AnsiBase.deactivate
:abstractmethod:

```{autodoc2-docstring} adorable.ansi.AnsiBase.deactivate
```

````

````{py:method} __add__(other: adorable.ansi.AnsiBase) -> adorable.ansi.AnsiBase
:canonical: adorable.ansi.AnsiBase.__add__
:abstractmethod:

```{autodoc2-docstring} adorable.ansi.AnsiBase.__add__
```

````

````{py:property} begin
:canonical: adorable.ansi.AnsiBase.begin
:type: str

```{autodoc2-docstring} adorable.ansi.AnsiBase.begin
```

````

````{py:property} end
:canonical: adorable.ansi.AnsiBase.end
:type: str

```{autodoc2-docstring} adorable.ansi.AnsiBase.end
```

````

````{py:method} is_supported(stream: typing.IO | None = None) -> bool
:canonical: adorable.ansi.AnsiBase.is_supported
:classmethod:

```{autodoc2-docstring} adorable.ansi.AnsiBase.is_supported
```

````

`````

`````{py:class} Ansi
:canonical: adorable.ansi.Ansi

Bases: {py:obj}`adorable.ansi.AnsiBase`

````{py:attribute} _children
:canonical: adorable.ansi.Ansi._children
:type: list[adorable.ansi.AnsiBase]
:value: >
   'field(...)'

```{autodoc2-docstring} adorable.ansi.Ansi._children
```

````

````{py:method} activate() -> set[str]
:canonical: adorable.ansi.Ansi.activate

```{autodoc2-docstring} adorable.ansi.Ansi.activate
```

````

````{py:method} deactivate() -> set[str]
:canonical: adorable.ansi.Ansi.deactivate

```{autodoc2-docstring} adorable.ansi.Ansi.deactivate
```

````

````{py:method} __add__(other: adorable.ansi.AnsiBase) -> adorable.ansi.AnsiBase
:canonical: adorable.ansi.Ansi.__add__

```{autodoc2-docstring} adorable.ansi.Ansi.__add__
```

````

`````

````{py:function} empty() -> adorable.ansi.Ansi
:canonical: adorable.ansi.empty

```{autodoc2-docstring} adorable.ansi.empty
```
````
