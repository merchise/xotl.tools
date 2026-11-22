`xotl.tools.bases`:mod: - Numeric base 32 and base 64 integer representations
=============================================================================

.. testsetup::

   from xotl.tools.bases import *

.. automodule:: xotl.tools.bases
   :members: int2str, str2int, B32, B64


Migration guidance
------------------

The entire module is deprecated since 3.6.0, without a promised removal version.  Its functions
and the conversion methods of its classes keep their existing behavior, and emit a
`DeprecationWarning`:class: when called.

- For references and unique names, use plain integers or the `uuid`:mod: module (e.g.
  ``uuid.uuid4().hex``) instead of encoding integers in a compact base.

- Replace `str2int`:func: and ``B32.basetoint`` with ``int(src, base)``, which accepts bases
  from 2 to 36 with the same digits as this module's default table.  Unlike `str2int`:func:,
  `int`:func: is always case-insensitive, and doesn't support custom tables or bases above 36.

- Replace `int2str`:func: for bases 2, 8 and 16 with ``format(number, "b")``, ``format(number,
  "o")`` and ``format(number, "x")``.  The standard library has no formatter for other bases or
  custom tables; inline a ``divmod`` loop where they are really needed.
