# flake8: noqa

from typing import Any, TypeVar, overload

from collections.abc import Callable, Iterable, Iterator, Mapping, Sequence
from contextlib import AbstractContextManager
from functools import cached_property

from typing_extensions import Generic, Protocol, deprecated
from xotl.tools.symbols import Unset

# def adapt_exception(value: tuple[type[KeyError], str] | str | int | None, **kwargs) -> KeyError | None: ...
Getter = Callable[[Any], Callable[[str, Any], Any]]
Setter = Callable[[Any], Callable[[str, Any], None]]

def dict_merge(*dicts: dict, **others) -> dict: ...
def extract_attrs(obj: Any, *names: str, default: Any = ...) -> tuple[Any, ...]: ...
@deprecated("xotl.tools.objects.fulldir is deprecated; use dir() instead.")
def fulldir(obj: Any) -> set[str]: ...
def get_first_of(
    source: Any, *keys: str, default: Any = ..., pred: Callable[[Any], bool] = ...
) -> Any | None: ...
def get_traverser(
    *paths: str, default: Any = ..., sep: str = ..., getter: Getter = ...
) -> Callable: ...
def traverse(
    obj: Any,
    path: str,
    default: Any = Unset,
    sep: str = ".",
    getter: Getter | None = None,
) -> Any: ...
@deprecated("xotl.tools.objects.import_object is deprecated; use pkgutil.resolve_name instead.")
def import_object(
    name: object | str,
    package: str = ...,
    sep: str = ...,
    default: Any = ...,
    **kwargs,
) -> Any: ...
def iterate_over(source: Any, *keys) -> Iterator[Any]: ...
def pop_first_of(source: Any, *keys: str, default: Any = ...) -> Any: ...
def popattr(obj: Any, name: str, default: Any = None) -> Any: ...
def save_attributes(
    obj: Any, *attrs: str, getter: Getter = ..., setter: Setter = ...
) -> AbstractContextManager: ...
def smart_copy(*args, defaults=...) -> dict[str, Any]: ...
def smart_getter(obj: Any, strict: bool = ...) -> Callable[[str, Any], Any]: ...
def smart_getter_and_deleter(obj: Any) -> Callable[[str, Any], Any]: ...
def smart_setter(obj: Any) -> Callable[[str, Any], None]: ...
def temp_attributes(
    obj: Any, attrs: dict[Any, Any], getter: Getter = ..., setter: Setter = ...
) -> AbstractContextManager: ...
def setdefaultattr(obj: Any, name: str, value: Any) -> Any: ...
def xdir(
    obj: Any,
    getter: Callable[[Any, str], Any],
    filter: Callable[[str, Any], bool] | None = None,
    _depth: int = 0,
) -> Iterable[tuple[str, Any]]: ...
def fdir(
    obj: Any,
    getter: Callable[[Any, str], Any] | None = None,
    filter: Callable[[str, Any], bool] | None = None,
) -> Iterable[str]: ...

class lazy:
    def __init__(self, value: Any, *args, **kawrgs) -> None: ...
    def __call__(self) -> Any: ...

_R_co = TypeVar("_R_co", covariant=True)

class classproperty(Generic[_R_co]):
    fget: Callable[[Any], _R_co]
    fset: Callable[[Any, Any], None] | None
    fdel: Callable[[Any], None] | None
    def __init__(
        self,
        fget: Callable[[Any], _R_co],
        fset: Callable[[Any, Any], None] | None = None,
        fdel: Callable[[Any], None] | None = None,
        doc: str | None = None,
    ) -> None: ...
    def __get__(self, instance: Any, owner: type | None = None) -> _R_co: ...
    def __set__(self, instance: Any, value: Any) -> None: ...
    def __delete__(self, instance: Any) -> None: ...

@deprecated(
    "xotl.tools.objects.memoized_property is deprecated; use functools.cached_property instead."
)
class memoized_property(cached_property[_R_co]):
    def __init__(self, func: Callable[[Any], _R_co], doc: str | None = None) -> None: ...
    def reset(self, instance: Any) -> None: ...

@deprecated(
    "xotl.tools.objects.get_method_function is deprecated; use inspect.getattr_static instead."
)
def get_method_function(cls: Any, method_name: str) -> Callable[..., Any] | None: ...
@deprecated("xotl.tools.objects.build_documentation is deprecated; use inspect.getdoc instead.")
def build_documentation(
    cls: type, get_doc: Callable[[type], str | None] | None = None, deep: int = 1
) -> str: ...
@deprecated("xotl.tools.objects.fix_class_documentation is deprecated; use inspect.getdoc instead.")
def fix_class_documentation(
    cls: type,
    ignore: Sequence[str] | None = None,
    min_length: int = 10,
    deep: int = 1,
    default: Any = None,
) -> None: ...
@deprecated(
    "xotl.tools.objects.fix_method_documentation is deprecated; use inspect.getdoc instead."
)
def fix_method_documentation(
    cls: type,
    method_name: str,
    ignore: Sequence[str] | None = None,
    min_length: int = 10,
    deep: int = 1,
    default: Any = None,
) -> None: ...

T = TypeVar("T", bound=type)

@overload
def copy_class(
    cls: T,
    *,
    meta: type[T] | None = None,
    new_attrs: Mapping[str, Any] | None = None,
    new_name: str | None = None,
) -> T: ...
@overload
def copy_class(
    cls: T,
    *,
    meta: type[T] | None = None,
    new_attrs: Mapping[str, Any] | None = None,
    new_name: str | None = None,
    ignores: Sequence[str],
) -> type: ...
def validate_attrs(
    source: Any,
    target: Any,
    force_equals: Sequence[str] = (),
    force_differents: Sequence[str] = (),
) -> bool: ...

class SafeDataItem:
    def __init__(self, *args, **kwargs) -> None: ...
    def __get__(self, obj, owner): ...
    @staticmethod
    def slot(slot_name: str, *args, **kwargs) -> str: ...

B = TypeVar("B")
B_co = TypeVar("B_co", covariant=True)

class _FinalSubclassEnum(Protocol[B]):
    def __getattr__(self, clsname: str) -> type[B]: ...
    __members__: Mapping[str, type[B]]

FinalSubclassEnumeration: _FinalSubclassEnum

class DelegatedAttribute:
    def __init__(self, target_name: str, delegated_attr: str, default: Any = Unset) -> None: ...
    def __get__(self, instance, owner) -> Any: ...

def delegator(attribute: str, attrs_map: Mapping[str, str], metaclass: type = type) -> type: ...

C = TypeVar("C")

def iter_branch_subclasses(
    cls: type[C],
    *,
    include_this: bool = False,
    without_duplicates: bool = False,
) -> Iterator[type[C]]: ...
def get_branch_subclasses(
    cls: type[C],
    *,
    include_this: bool = False,
    without_duplicates: bool = False,
) -> list[type[C]]: ...

__all__ = (
    "DelegatedAttribute",
    "FinalSubclassEnumeration",
    "build_documentation",
    "classproperty",
    "copy_class",
    "delegator",
    "dict_merge",
    "extract_attrs",
    "fdir",
    "fix_class_documentation",
    "fix_method_documentation",
    "fulldir",
    "get_branch_subclasses",
    "get_first_of",
    "get_method_function",
    "get_traverser",
    "import_object",
    "iter_branch_subclasses",
    "iterate_over",
    "memoized_property",
    "multi_getter",
    "pop_first_of",
    "popattr",
    "save_attributes",
    "setdefaultattr",
    "smart_copy",
    "smart_getter",
    "smart_getter_and_deleter",
    "temp_attributes",
    "traverse",
    "validate_attrs",
    "xdir",
)
