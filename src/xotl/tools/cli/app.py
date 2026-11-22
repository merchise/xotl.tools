#!/usr/bin/env python
# -*- coding: utf-8 -*-
# ---------------------------------------------------------------------
# Copyright (c) Merchise Autrement [~º/~] and Contributors
# All rights reserved.
#
# This is free software; you can do what the LICENCE file allows you to.
#

"""A simple `main`:func: entry point for CLI based applications.

This module provides an example of how to use `xotl.tools.cli`:mod: to create a
CLI application.

.. deprecated:: 3.6.0
   This entire module is deprecated, as the whole `xotl.tools.cli`:mod:
   package.  Use a `Click <https://click.palletsprojects.com/>`_ group or a
   `Typer <https://typer.tiangolo.com/>`_ app as the entry point instead.  No
   removal version is promised.

"""

from typing_extensions import deprecated

from xotl.tools.cli.tools import _DEPRECATION_MESSAGE


@deprecated(_DEPRECATION_MESSAGE)
def main(default=None):
    """Execute a command.

    It can be given as the first program argument or it's the `default`
    command is defined.

    """
    import sys

    from xotl.tools.cli import _HELP_NAME as HELP_NAME
    from xotl.tools.cli import Command

    args = sys.argv[1:]
    if args and not args[0].startswith("-"):
        cmd_name = args[0]
        args = args[1:]
    else:
        cmd_name = default or Command.__settings__.get("default_command") or HELP_NAME
    cmds = Command._get_registry()
    cmd = cmds.get(cmd_name)
    if not cmd:
        print('Command "%s" not found!\n' % cmd_name)
        cmd = cmds.get(HELP_NAME)
        args = []
    sys.exit(cmd().run(args))


if __name__ == "__main__":
    main()


__all__ = ("main",)
