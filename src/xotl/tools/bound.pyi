from collections.abc import Callable, Generator
from datetime import timedelta
from typing import Any, Generic, ParamSpec, Protocol, TypeVar, overload

from typing_extensions import deprecated

_P = ParamSpec("_P")
_DP = ParamSpec("_DP")
_T = TypeVar("_T")

# What a boundary definition yields: True when the boundary condition is met.
_BoundaryGenerator = Generator[bool | None, Any, None]

class BoundedType(type): ...

class Bounded(Generic[_P, _T], metaclass=BoundedType):
    target: Callable[_P, Generator[_T, Any, Any]] | Generator[_T, Any, Any]
    def __init__(
        self, target: Callable[_P, Generator[_T, Any, Any]] | Generator[_T, Any, Any]
    ) -> None: ...
    def __call__(self, *args: _P.args, **kwargs: _P.kwargs) -> _T | None: ...
    def generate(self, *args: _P.args, **kwargs: _P.kwargs) -> Generator[_T, None, None]: ...
    @classmethod
    def build_pred(cls) -> _BoundaryGenerator: ...

class Boundary(Protocol):
    """A boundary condition ready to be applied to an unbounded function or generator."""

    @overload
    def __call__(self, target: Callable[_P, Generator[_T, Any, Any]], /) -> Bounded[_P, _T]: ...
    @overload
    def __call__(self, target: Generator[_T, Any, Any], /) -> Bounded[[], _T]: ...
    @classmethod
    def build_pred(cls) -> _BoundaryGenerator: ...

class BoundaryCondition(Generic[_DP]):
    name: str
    definition: Callable[_DP, _BoundaryGenerator]
    errors: tuple[type[Exception], ...]
    def __init__(
        self,
        definition: Callable[_DP, _BoundaryGenerator],
        name: str | None = None,
        errors: tuple[type[Exception], ...] | None = None,
    ) -> None: ...
    @property
    def receive_args(self) -> bool: ...
    def apply(self, args: tuple[Any, ...], kwargs: dict[str, Any]) -> type[Bounded[Any, Any]]: ...
    def build_generator(
        self, args: tuple[Any, ...], kwargs: dict[str, Any]
    ) -> _BoundaryGenerator: ...
    # A definition without parameters can be applied directly to the unbounded function or
    # generator; otherwise calling the condition with the definition's arguments gives the
    # boundary to apply.
    @overload
    def __call__(
        self: BoundaryCondition[[]], target: Callable[_P, Generator[_T, Any, Any]], /
    ) -> Bounded[_P, _T]: ...
    @overload
    def __call__(
        self: BoundaryCondition[[]], target: Generator[_T, Any, Any], /
    ) -> Bounded[[], _T]: ...
    @overload
    def __call__(self, *args: _DP.args, **kwargs: _DP.kwargs) -> Boundary: ...

class HighLevelBoundary(BoundaryCondition[_DP]): ...

class _BoundaryDecorator(Protocol):
    def __call__(
        self, definition: Callable[_DP, _BoundaryGenerator], /
    ) -> BoundaryCondition[_DP]: ...

@overload
def boundary(definition: Callable[_DP, _BoundaryGenerator], /) -> BoundaryCondition[_DP]: ...
@overload
def boundary(
    name: str | None = None,
    base: type[BoundaryCondition[Any]] = ...,
    errors: tuple[type[Exception], ...] | None = None,
) -> _BoundaryDecorator: ...
def timed(maxtime: timedelta | float) -> Boundary: ...
def times(n: int) -> Boundary: ...
def accumulated(mass: Any, *attrs: str, initial: Any = 0) -> Boundary: ...
def pred(func: Callable[[Any], bool], skipargs: bool = True) -> Boundary: ...
def until_errors(
    error: type[Exception],
    *errors: type[Exception],
    on_error: Callable[[], None] | None = None,
) -> Boundary: ...
@deprecated(
    "xotl.tools.bound.until is deprecated; use timed, times, pred, until_errors, or accumulated "
    "instead."
)
def until(**kwargs: Any) -> Boundary: ...

# What whenall and whenany accept as subordinates.
_Subordinate = (
    BoundaryCondition[[]]
    | Boundary
    | type[Bounded[Any, Any]]
    | Callable[[], _BoundaryGenerator]
    | _BoundaryGenerator
)

def whenall(*subordinates: _Subordinate) -> Boundary: ...
def whenany(*preds: _Subordinate) -> Boundary: ...

__all__ = (
    "BoundaryCondition",
    "Bounded",
    "accumulated",
    "boundary",
    "pred",
    "timed",
    "times",
    "until",
    "until_errors",
    "whenall",
    "whenany",
)
