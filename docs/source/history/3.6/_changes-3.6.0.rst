.. rubric:: Removals

- Removed ``xotl.tools.names.namelist`` and ``strlist``, deprecated since 3.0.0.  Use ordinary
  lists, explicitly converting objects with ``nameof`` or ``str`` where needed.

- Removed ``xotl.tools.future.datetime.strftime``.  Call the standard-library ``date.strftime`` or
  ``datetime.strftime`` method on the value instead.

- Removed ``xotl.tools.params.check_default``, deprecated since 3.0.0.  Use an explicit optional
  parameter with a sentinel default, and positional-only syntax where appropriate.

- Removed ``xotl.tools.records`` and its field readers.  Use dataclasses or explicit parsing and
  validation of input records instead.

- Removed the ``xotl.tools.future.collections.defaultdict`` alias.  Use ``DefaultDict`` for the
  extended default factory protocol, or ``collections.defaultdict`` for the standard behavior.

- Removed ``xotl.tools.modules.copy_members``.  Use explicit imports and re-exports instead.

- Removed ``xotl.tools.modules.force_module``.  Pass module objects explicitly or use
  ``importlib.import_module`` for module names instead of inspecting the caller's stack.

- Removed ``xotl.tools.decorator``, including ``decorator.meta.decorator``.  Implement decorators
  as ordinary Python functions with explicit signatures and use ``functools.wraps`` as needed.

- Removed ``xotl.tools.values`` and its ``simple`` and ``ids`` submodules, including
  ``str_coerce`` and ``str_uuid``.  Use explicit validation and conversions, collection ABCs,
  and the standard ``uuid`` module instead.

- Removed ``xotl.tools.fp.prove`` and ``fp.prove.semantic``.  Use explicit validation,
  exception handling, and conversion instead.  The retained parameter-schema classes keep
  their coercion protocol through a private implementation, independent of the removed APIs.

- Removed ``xotl.tools.params.single`` after removing its proof-framework consumers.
  Use explicit argument-shape checks where needed.

.. rubric:: Changes

- Retained helpers no longer import ``xotl.tools.params``.  Their existing argument ordering
  and supported calling forms are preserved; required positional arguments are declared
  directly where possible, and genuine variadic constraints are validated locally.

- ``xotl.tools.bound.boundary`` no longer depends on the removed decorator factory.  Its bare,
  empty-parentheses, and positional or keyword configuration forms remain supported.

- `~xotl.tools.string.slugify`:func: remains supported and no longer depends on the deprecated
  parameter-schema and coercion helpers.  Its implementation now declares the documented parameters
  directly, using Python's native argument binding instead of manually parsing ``*args, **kwargs``.
  Use the documented names ``invalid_chars`` and ``valid_chars`` instead of the legacy aliases
  ``invalid`` and ``valid``.  Unknown keywords, excess positional arguments, and duplicate arguments
  now raise ``TypeError`` instead of being silently accepted.

- `~xotl.tools.modules.moduleproperty`:func: passes ``doc`` to its ``base`` only when given, so
  that bases such as `functools.cached_property`:class: can be used.

- The type stub of `~xotl.tools.objects.classproperty`:class: matches its runtime signature: it
  accepts ``fset``, ``fdel`` and ``doc``, and type checkers accept assigning and deleting it through
  instances.

- `xotl.tools.bound`:mod: is now typed: type checkers see the parameters of each boundary
  definition, and a bounded function keeps the parameters and yield type of the function it
  bounds.  `~xotl.tools.bound.until_errors`:func: now declares its first exception as the required
  parameter ``error`` and ``on_error`` as keyword-only; the calls it accepts are unchanged.

.. rubric:: Deprecations

- Deprecate the entire `xotl.tools.clipping`:mod: module for removal in 4.0.0, including ``crop``,
  ``small``, ``short``, ``crop_iterator``, its constants, and the ``__crop__`` protocol.  Prefer
  `reprlib`:mod: for abbreviated object representations.  Existing clipping behavior is retained;
  migration requires reviewing output differences and reprlib features added in Python 3.11+.

- Deprecate the entire `xotl.tools.cpystack`:mod: module.
  Prefer `traceback`:mod: and `inspect`:mod: for exception reporting and frame inspection, and
  explicit argument passing instead of searching callers' arguments.  This deprecation preserves
  existing signatures and behavior; on-use warnings do not add frames to the inspected stack.

- Deprecate the entire `xotl.tools.fp.option`:mod: module, including ``Maybe``, ``Just``, ``Wrong``,
  their helpers, ``take``, and the singleton values.
  Prefer ordinary values, ``None`` or `xotl.tools.symbols.Unset`:obj: for absence, and exceptions
  for failures.  Compare ``Unset`` by identity rather than truthiness or equality.
  Existing wrapping behavior and singleton identities are retained for compatibility.

- Deprecate `xotl.tools.objects`:mod: helpers superseded by the standard library:
  ``memoized_property`` (use `functools.cached_property`:class:), ``import_object`` (use
  `pkgutil.resolve_name`:func:), ``fulldir`` (use `dir`:func:), ``get_method_function`` (use
  `inspect.getattr_static`:func:), and ``fix_class_documentation``, ``fix_method_documentation``
  and ``build_documentation`` (use `inspect.getdoc`:func:).  Their existing behavior is
  retained.  See the `xotl.tools.objects`:mod: migration guidance for the differences.

- Deprecate the entire `xotl.tools.future.threading`:mod: module, including ``async_call`` and
  ``sync_call``.  Prefer `asyncio`:mod: with ``async``/``await``, and `concurrent.futures`:mod: to
  run blocking functions in threads.  Existing behavior is retained.  See the
  `xotl.tools.future.threading`:mod: migration guidance for the differences.

- Deprecate the entire `xotl.tools.keywords`:mod: module.  Use `keyword.iskeyword`:func:
  directly where keyword names need special treatment.  Existing behavior is retained.

- Deprecate ``check``, ``ok``, ``predicate``, ``is_type``, and ``check_no_extra_kwargs`` in
  `xotl.tools.validators`:mod:.  Use Pydantic, or explicit checks that raise exceptions, instead.
  Existing behavior is retained.  The identifier validators in
  `xotl.tools.validators.identifiers`:mod: are not deprecated.

- Deprecate `xotl.tools.string.cut_prefix`:func: and `~xotl.tools.string.cut_suffix`:func:.  Use
  `str.removeprefix`:meth: and `str.removesuffix`:meth: instead.

- Deprecate `xotl.tools.bound.until`:func:, whose keyword dispatch can't be checked by static type
  checkers.  Use the boundary definition matching its keyword directly:
  `~xotl.tools.bound.timed`:func:, `~xotl.tools.bound.times`:func:, `~xotl.tools.bound.pred`:func:,
  `~xotl.tools.bound.until_errors`:func:, or `~xotl.tools.bound.accumulated`:func:.

- Deprecate the entire `xotl.tools.bases`:mod: module, including ``int2str``, ``str2int``,
  ``B32`` and ``B64``.  Use plain integers or `uuid`:mod: for references, and `int`:func: and
  `format`:func: for numeric bases.  Existing behavior is retained.

- Deprecate undocumented definitions that nothing in xotl.tools uses, without replacement unless
  noted: ``xotl.tools.names.simple_name``; ``xotl.tools.objects.xproperty`` and
  ``staticproperty``; ``xotl.tools.fs.iter_dict_files``, ``regex_rename``, ``get_regex_filter``,
  ``get_wildcard_filter``, ``get_mime_filter``, ``nice_size``, ``set_stat`` and ``read_file``
  (use `pathlib.Path.read_text`:meth:); ``xotl.tools.future.datetime.WEEKDAY`` (use the
  `calendar`:mod: day constants) and ``ISOWEEKDAY``; ``xotl.tools.future.itertools.pop_first``
  and ``multi_pop``; and the entire ``xotl.tools.tasking.lock`` and ``xotl.tools.tasking.safe``
  modules.  Existing behavior is retained.

- Deprecate the entire `xotl.tools.cli`:mod: package, including `xotl.tools.cli.app`:mod: and
  `xotl.tools.cli.tools`:mod:, in favor of `Click <https://click.palletsprojects.com/>`_ or `Typer
  <https://typer.tiangolo.com/>`_.  Every public definition now warns when used, with a message
  naming the replacement; importing the package no longer warns.  Existing behavior is retained.
  See the `xotl.tools.cli`:mod: migration guidance.

- Deprecate the entire `xotl.tools.future.csv`:mod: module.  Use the standard `csv`:mod: module:
  ``list(csv.reader(data, ...))`` instead of ``parse`` and `csv.unix_dialect`:class: instead of
  ``unix_dialect``.  Existing behavior is retained.
