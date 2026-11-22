`xotl.tools.objects`:mod: - Functions for dealing with objects
==============================================================

.. testsetup::

   from xotl.tools.objects import *

.. automodule:: xotl.tools.objects
   :members: validate_attrs, iterate_over, smart_getter,
	     smart_getter_and_deleter, popattr, setdefaultattr, copy_class,
	     fulldir, classproperty, import_object

.. autofunction:: get_first_of(sources, *keys, default=None, pred=None)

.. autofunction:: xdir(obj, filter=None, attr_filter=None, value_filter=None, getattr=None)

.. autofunction:: fdir(obj, filter=None, attr_filter=None, value_filter=None, getattr=None)

.. autofunction:: smart_copy(*sources, target, *, defaults=False)

.. autofunction:: extract_attrs(obj, *names, default=Unset)

.. autofunction:: traverse(obj, path, default=Unset, sep='.', getter=None)

.. autofunction:: get_traverser(*paths, default=Unset, sep='.', getter=None)

.. autofunction:: dict_merge(*dicts, **other)

.. autofunction:: pop_first_of(source, *keys, default=None)

.. autofunction:: fix_class_documentation

.. autofunction:: fix_method_documentation

.. autofunction:: build_documentation

.. autofunction:: get_method_function

.. autofunction:: multi_getter

.. autofunction:: get_branch_subclasses

.. autofunction:: iter_branch_subclasses

.. autofunction:: FinalSubclassEnumeration

.. autofunction:: save_attributes(obj, *attributes, getter=None, setter=None)

.. autofunction:: temp_attributes(obj, attrs, getter=None, setter=None)

.. autoclass:: memoized_property
   :members: reset

   .. versionadded:: 1.8.1 Ported from ``xoutil.decorator.memoized_property``.

   .. versionadded:: 2.11.0 Subclass of `functools.cached_property`:class: in
                     Python 3.8+.

.. autofunction:: delegator

.. autoclass:: DelegatedAttribute


Migration guidance
==================

The following helpers are deprecated since 3.6.0 because the standard library now covers them.
No removal version is promised.  They keep their existing signatures and behavior, and emit a
`DeprecationWarning`:class: when used.

- `memoized_property`:class: → `functools.cached_property`:class:.  The ``doc`` argument has no
  equivalent; ``cached_property`` takes the docstring of the decorated function.  Replace
  ``Class.attr.reset(instance)`` with ``instance.__dict__.pop("attr", None)``, or with ``del
  instance.attr`` when the value is known to be cached.

- `import_object`:func: → `pkgutil.resolve_name`:func:.  ``resolve_name`` accepts both
  ``package.module.name`` and ``package.module:name``, but it only accepts strings and has no
  ``package`` (relative imports), ``sep``, or ``default`` arguments.  It raises `ImportError`:class:
  or `AttributeError`:class: for unresolvable names, and `ValueError`:class: for malformed ones;
  handle them explicitly where ``default`` was used.

- `fulldir`:func: → ``set(dir(obj))``.  Unlike ``fulldir``, `dir`:func: honors custom ``__dir__``
  implementations; use ``object.__dir__(obj)`` to bypass them.  The existing ``fulldir`` raises
  `TypeError`:class: when given a class; deprecation does not repair that.

- `get_method_function`:func: → ``inspect.getattr_static(cls, name, None)``.  ``getattr_static``
  returns the first attribute found in the MRO, including non-callable ones and ``classmethod``
  objects, which ``get_method_function`` skips.  When given an instance it also looks in the
  instance's ``__dict__``; pass the class to look only at class attributes.

- `fix_class_documentation`:func:, `fix_method_documentation`:func:, and
  `build_documentation`:func: → `inspect.getdoc`:func:.  ``getdoc`` reads the inherited
  documentation of classes and overridden methods when it is needed, instead of modifying
  ``__doc__``.  It returns only the nearest documented level, without ``=== <Class> ===``
  headers, and has no ``ignore``, ``min_length``, ``deep`` or ``default`` arguments.
