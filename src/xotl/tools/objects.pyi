# flake8: noqa

from typing import (
    Any,
    Callable,
    ContextManager,
    Dict,
    Iterable,
    Iterator,
    List,
    Mapping,
    Optional,
    Sequence,
    Set,
    Tuple,
    Type,
    TypeVar,
    Union,
    overload,
)

from functools import cached_property

from typing_extensions import Generic, Protocol, deprecated
from xotl.tools.symbols import Unset

# def adapt_exception(value: Optional[Union[Tuple[Type[KeyError], str], str, int]], **kwargs) -> Optional[KeyError]: ...
Getter = Callable[[Any], Callable[[str, Any], Any]]
Setter = Callable[[Any], Callable[[str, Any], None]]

def dict_merge(*dicts: Dict, **others) -> Dict: ...
def extract_attrs(obj: Any, *names: str, default: Any = ...) -> Tuple[Any, ...]: ...
@deprecated("xotl.tools.objects.fulldir is deprecated; use dir() instead.")
def fulldir(obj: Any) -> Set[str]: ...
def get_first_of(
    source: Any, *keys: str, default: Any = ..., pred: Callable[[Any], bool] = ...
) -> Optional[Any]: ...
def get_traverser(
    *paths: str, default: Any = ..., sep: str = ..., getter: Getter = ...
) -> Callable: ...
def traverse(
    obj: Any,
    path: str,
    default: Any = Unset,
    sep: str = ".",
    getter: Optional[Getter] = None,
) -> Any: ...
@deprecated("xotl.tools.objects.import_object is deprecated; use pkgutil.resolve_name instead.")
def import_object(
    name: Union[object, str],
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
) -> ContextManager: ...
def smart_copy(*args, defaults=...) -> Dict[str, Any]: ...
def smart_getter(obj: Any, strict: bool = ...) -> Callable[[str, Any], Any]: ...
def smart_getter_and_deleter(obj: Any) -> Callable[[str, Any], Any]: ...
def smart_setter(obj: Any) -> Callable[[str, Any], None]: ...
def temp_attributes(
    obj: Any, attrs: Dict[Any, Any], getter: Getter = ..., setter: Setter = ...
) -> ContextManager: ...
def setdefaultattr(obj: Any, name: str, value: Any) -> Any: ...
def xdir(
    obj: Any,
    getter: Callable[[Any, str], Any],
    filter: Optional[Callable[[str, Any], bool]] = None,
    _depth: int = 0,
) -> Iterable[Tuple[str, Any]]: ...
def fdir(
    obj: Any,
    getter: Optional[Callable[[Any, str], Any]] = None,
    filter: Optional[Callable[[str, Any], bool]] = None,
) -> Iterable[str]: ...

class lazy:
    def __init__(self, value: Any, *args, **kawrgs) -> None: ...
    def __call__(self) -> Any: ...

_R_co = TypeVar("_R_co", covariant=True)

class classproperty(Generic[_R_co]):
    def __init__(self, method: Callable[[Any], _R_co]) -> None: ...
    def __get__(self, instance: Any, cls: Optional[type] = ...) -> _R_co: ...

@deprecated(
    "xotl.tools.objects.memoized_property is deprecated; use functools.cached_property instead."
)
class memoized_property(cached_property[_R_co]):
    def __init__(self, func: Callable[[Any], _R_co], doc: Optional[str] = None) -> None: ...
    def reset(self, instance: Any) -> None: ...

@deprecated(
    "xotl.tools.objects.get_method_function is deprecated; use inspect.getattr_static instead."
)
def get_method_function(cls: Any, method_name: str) -> Optional[Callable[..., Any]]: ...
@deprecated("xotl.tools.objects.build_documentation is deprecated; use inspect.getdoc instead.")
def build_documentation(
    cls: type, get_doc: Optional[Callable[[type], Optional[str]]] = None, deep: int = 1
) -> str: ...
@deprecated("xotl.tools.objects.fix_class_documentation is deprecated; use inspect.getdoc instead.")
def fix_class_documentation(
    cls: type,
    ignore: Optional[Sequence[str]] = None,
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
    ignore: Optional[Sequence[str]] = None,
    min_length: int = 10,
    deep: int = 1,
    default: Any = None,
) -> None: ...

T = TypeVar("T", bound=type)

@overload
def copy_class(
    cls: T,
    *,
    meta: Optional[Type[T]] = None,
    new_attrs: Optional[Mapping[str, Any]] = None,
    new_name: Optional[str] = None,
) -> T: ...
@overload
def copy_class(
    cls: T,
    *,
    meta: Optional[Type[T]] = None,
    new_attrs: Optional[Mapping[str, Any]] = None,
    new_name: Optional[str] = None,
    ignores: Sequence[str],
) -> Type: ...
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
    def __getattr__(self, clsname: str) -> Type[B]: ...
    __members__: Mapping[str, Type[B]]

FinalSubclassEnumeration: _FinalSubclassEnum

class DelegatedAttribute:
    def __init__(self, target_name: str, delegated_attr: str, default: Any = Unset) -> None: ...
    def __get__(self, instance, owner) -> Any: ...

def delegator(attribute: str, attrs_map: Mapping[str, str], metaclass: type = type) -> type: ...

C = TypeVar("C")

def iter_branch_subclasses(
    cls: Type[C],
    *,
    include_this: bool = False,
    without_duplicates: bool = False,
) -> Iterator[Type[C]]: ...
def get_branch_subclasses(
    cls: Type[C],
    *,
    include_this: bool = False,
    without_duplicates: bool = False,
) -> List[Type[C]]: ...
