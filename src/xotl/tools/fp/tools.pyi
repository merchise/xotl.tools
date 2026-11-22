from collections.abc import Callable
from typing import Any, TypeVar, overload

from typing_extensions import Literal

A = TypeVar("A")
B = TypeVar("B")
C = TypeVar("C")
Z = TypeVar("Z")
X = TypeVar("X")
Y = TypeVar("Y")

def identity(arg: C) -> C: ...
@overload
def compose(
    f: Callable[[A], B],
    g: Callable[[C], A],
) -> Callable[[C], B]: ...
@overload
def compose(
    z: Callable[[B], Z],
    f: Callable[[A], B],
    g: Callable[[C], A],
) -> Callable[[C], Z]: ...
@overload
def compose(
    x: Callable[[Z], X],
    z: Callable[[B], Z],
    f: Callable[[A], B],
    g: Callable[[C], A],
) -> Callable[[C], X]: ...
@overload
def compose(
    y: Callable[[X], Y],
    x: Callable[[Z], X],
    z: Callable[[B], Z],
    f: Callable[[A], B],
    g: Callable[[C], A],
) -> Callable[[C], Y]: ...
@overload
def compose(*fn: Callable[[A], A]) -> Callable[[A], A]: ...
def constant(A) -> Callable[..., A]: ...
@overload
def fst(pair: tuple[A, B]) -> A: ...
@overload
def fst(pair: tuple[A, B], strict: Literal[True]) -> A: ...
@overload
def fst(pair: tuple[A, ...], strict: Literal[False]) -> A: ...
@overload
def snd(pair: tuple[A, B]) -> B: ...
@overload
def snd(pair: tuple[A, B], strict: Literal[True]) -> B: ...
@overload
def snd(pair: tuple[B, ...], strict: Literal[False]) -> B: ...

class pos_args(tuple[Any, ...]): ...
class kw_args(dict[str, Any]): ...

class full_args(tuple[tuple[Any, ...], dict[str, Any]]):
    @staticmethod
    def parse(arg: Any) -> full_args | pos_args | kw_args: ...

__all__ = (
    "compose",
    "constant",
    "fst",
    "full_args",
    "identity",
    "kw_args",
    "pos_args",
    "snd",
)
