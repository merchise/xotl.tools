`xotl.tools.future.csv`:mod: - CSV parsing and writing extensions
=================================================================

.. module:: xotl.tools.future.csv

.. versionadded:: 1.8.4

This module extends the standard library's `csv`:mod:.

.. data:: unix_dialect

   The standard `csv.unix_dialect`:class:, re-exported.

.. autofunction:: parse


Migration guidance
------------------

The entire module is deprecated since 3.6.0, without a promised removal version.  The standard
`csv`:mod: module covers everything it offers.  `parse`:func: keeps its existing behavior, and
emits a `DeprecationWarning`:class: when called.

- Replace ``parse(data, ...)`` with ``list(csv.reader(data, ...))``, which takes the same
  arguments.  Pass lines that are already text: unlike `parse`:func:, `csv.reader`:func: doesn't
  convert each line with `str`:class:.

- Replace ``unix_dialect`` with `csv.unix_dialect`:class:, and the undocumented ``reader`` and
  ``DefaultDialect`` with `csv.reader`:func: and `csv.unix_dialect`:class:.

- For richer needs, use a dedicated package, e.g. `pandas <https://pandas.pydata.org/>`_ or
  `Polars <https://pola.rs/>`_ for tabular data, or `CleverCSV
  <https://github.com/alan-turing-institute/CleverCSV>`_ for dialect detection of messy files.
