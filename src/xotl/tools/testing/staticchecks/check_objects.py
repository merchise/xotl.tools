from typing import ClassVar

from xotl.tools.objects import classproperty, copy_class


class Foo:
    @classmethod
    def get_name(cls) -> str:
        return cls.__name__

    @classproperty
    def class_name(cls):
        return cls.get_name()

    @classproperty
    def label(cls) -> str:
        return cls.get_name().lower()


class Counter:
    count = 0

    def _get_count(cls) -> int:
        return cls.count

    def _set_count(cls, value: int) -> None:
        cls.count = value

    def _del_count(cls) -> None:
        cls.count = 0

    counter = classproperty(_get_count, _set_count, _del_count, "The shared count.")


class Bar(Foo):
    label: ClassVar[str] = "bar"


def check_str(s: str) -> str:
    return s


def check_int(i: int) -> int:
    return i


def check_foo(f: Foo) -> Foo:
    return f


if __name__ == "__main__":
    foo = Foo()
    check_str(foo.class_name)
    check_str(Foo.label)
    check_str(Bar.label)

    counter = Counter()
    counter.counter = 1
    check_int(Counter.counter)
    del counter.counter

    Foo2 = copy_class(Foo, new_name="Foo2")
    foo2 = Foo2()
    check_foo(foo2)
    check_str(foo2.class_name)
