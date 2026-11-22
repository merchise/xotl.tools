=========================================================================
 `xotl.tools.keywords`:mod: -- Tools for manage Python keywords as names
=========================================================================

.. automodule:: xotl.tools.keywords
   :members:


Migration guidance
------------------

The entire module is deprecated since 3.6.0, without a promised removal version.  Its functions
keep their existing behavior, and emit a `DeprecationWarning`:class: when called.

Use `keyword.iskeyword`:func: directly where keyword names need special treatment:

.. code-block:: python

   from keyword import iskeyword

   attr = f"{name}_" if iskeyword(name) else name
   value = getattr(obj, attr, None)

- Replace `suffix_kwd`:func: with ``f"{name}_" if iskeyword(name) else name``.

- Replace `org_kwd`:func: with ``name[:-1] if name.endswith("_") and iskeyword(name[:-1]) else
  name``.

- Replace `getkwd`:func:, `setkwd`:func:, and `delkwd`:func: with `getattr`:func:,
  `setattr`:func:, and `delattr`:func: on the suffixed name.  Note that ``getkwd`` defaults to
  ``None`` while ``getattr`` raises `AttributeError`:class: unless given a default.

- Replace `kwd_getter`:func:, `kwd_setter`:func:, and `kwd_deleter`:func: with
  `functools.partial`:func: or a small function using the replacements above.

`keyword.iskeyword`:func: only recognizes hard keywords.  Soft keywords such as ``match``,
``case``, ``type``, and ``_`` are valid identifiers and are not suffixed.
