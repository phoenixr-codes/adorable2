import os
import io
import typing
from attrs import define, Factory
from typing import override
from collections.abc import Mapping
from contextlib import contextmanager


@contextmanager
def env(environ: Mapping[str, str], *, isolated: bool = False):
    """Runs a code block with a configured environment.

    # Parameters

    * `environ` -- The environment to patch.
    * `isolated` -- Whether the existing environment should be updated or
      overwritten.

    # Examples

    ```python
    assert os.getenv("FOO") is None
    with env({"FOO": "Hello"}):
        assert os.getenv("FOO") == "Hello"
    assert os.getenv("FOO") is None
    ```
    """
    original_env = os.environ.copy()
    if isolated:
        os.environ.clear()
    os.environ.update({k: str(v) for k, v in environ.items()})
    try:
        yield
    finally:
        os.environ.clear()
        os.environ.update(original_env)

@define(weakref_slot=False)
class FakeTTY(io.TextIOWrapper):
    buffer: typing.IO[bytes] = Factory(io.BytesIO)

    @override
    def isatty(self) -> bool:
        return True
