==============================================================
 `xotl.tools.cli`:mod: -- Command line application facilities
==============================================================

.. automodule:: xotl.tools.cli
   :members:

Applications
============

.. automodule:: xotl.tools.cli.app
   :members:

Tools
=====

.. automodule:: xotl.tools.cli.tools
   :members:

Migration guidance
==================

The entire package is deprecated since 3.6.0, without a promised removal version.  Its public
definitions keep their existing behavior, and emit a `DeprecationWarning`:class: when used:
subclassing `~xotl.tools.cli.Command`:class:, calling its class methods or reading its
``registry``, running `~xotl.tools.cli.Help`:class:, reading ``HELP_NAME``, and calling the
functions in `xotl.tools.cli.app`:mod: and `xotl.tools.cli.tools`:mod:.  Importing the package
doesn't warn.

Use `Click <https://click.palletsprojects.com/>`_ or `Typer <https://typer.tiangolo.com/>`_
instead:

- Replace `~xotl.tools.cli.Command`:class: subclasses and the ``registry`` with Click commands in a
  ``click.Group``, or Typer commands in a ``typer.Typer`` app.

- Replace ``Command.run`` with the decorated command function, declaring options and arguments as
  its parameters.

- Replace `~xotl.tools.cli.app.main`:func: and the default command with the group or app as the
  entry point; use ``invoke_without_command=True`` in Click, or a callback in Typer.

- Replace `~xotl.tools.cli.Help`:class: and ``HELP_NAME`` with the built-in ``--help`` of Click
  and Typer.

- Replace `~xotl.tools.cli.tools.command_name`:func: and
  `~xotl.tools.cli.tools.hyphen_name`:func: with explicit command names; both Click and Typer
  derive hyphenated names from function names.

- Replace `~xotl.tools.cli.tools.program_name`:func: with
  ``click.get_current_context().info_name``, or ``sys.argv[0]``.
