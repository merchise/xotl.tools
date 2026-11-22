#!/usr/bin/env python
# -*- coding: utf-8 -*-
# ---------------------------------------------------------------------
# Copyright (c) Merchise Autrement [~º/~] and Contributors
# All rights reserved.
#
# This is free software; you can do what the LICENCE file allows you to.
#

"""Tools for Command-Line Interface (CLI) applications.

.. deprecated:: 3.6.0
   The entire package is deprecated, including `xotl.tools.cli.app`:mod: and
   `xotl.tools.cli.tools`:mod:.  Use `Click`_ or `Typer`_ instead.  No removal
   version is promised.  It was first announced as deprecated in 2.1.11.

CLI is a mean of interaction with a computer program where the user (or
client) issues commands to the program in the form of successive lines of text
(command lines).

Commands can be registered by:

  - sub-classing the `Command`:class:,
  - using `~abc.ABCMeta.register`:meth: ABC mechanism for virtual sub-classes,
  - redefining ``Command.sub_commands`` class method.

.. versionadded:: 1.4.1


.. _Click: https://click.palletsprojects.com/
.. _Typer: https://typer.tiangolo.com/

"""

from abc import ABC, ABCMeta, abstractmethod
from typing import TYPE_CHECKING, Any, Final
from warnings import warn

from typing_extensions import deprecated

from xotl.tools.cli.tools import _DEPRECATION_MESSAGE
from xotl.tools.cli.tools import _command_name as command_name
from xotl.tools.cli.tools import _program_name as program_name
from xotl.tools.objects import classproperty

# The module defines `Command` and `Help` on import; only subsequent API usage should warn.
_INITIALIZING = True


@deprecated(_DEPRECATION_MESSAGE, category=None)
class CommandMeta(ABCMeta):
    """Meta-class for all commands."""

    def __new__(meta, name, bases, namespace):
        if not _INITIALIZING:
            warn(_DEPRECATION_MESSAGE, DeprecationWarning, stacklevel=2)
        cls = super(CommandMeta, meta).__new__(meta, name, bases, namespace)
        cls.__subcommands_registry__ = set()
        return cls

    def register(cls, subclass):
        """Register a virtual subclass of a Command.

        Returns the sub-command, to allow usage as a class decorator.

        .. note:: Python 3.7 hides internal registry (``_abc_registry``), so
                  a sub-commands registry is implemented.

        """
        warn(_DEPRECATION_MESSAGE, DeprecationWarning, stacklevel=2)
        cls.__subcommands_registry__.add(subclass)
        res = super(CommandMeta, cls).register(subclass)
        if res is None:
            res = subclass
        return res

    def cli_name(cls):
        """Calculate the command name.

        Standard method uses `~xotl.tools.cli.tools.hyphen_name`.  Redefine it
        to obtain a different behaviour.

        Example::

            >>> class MyCommand(Command):
            ...     pass

            >>> MyCommand.cli_name() == 'my-command'
            True

        """
        from xotl.tools.cli.tools import _hyphen_name as hyphen_name

        warn(_DEPRECATION_MESSAGE, DeprecationWarning, stacklevel=2)

        unset = object()
        names = ("command_cli_name", "__command_name__")
        i, res = 0, unset
        while i < len(names) and res is unset:
            name = names[i]
            res = getattr(cls, names[i], unset)
            if res is unset:
                i += 1
            elif not isinstance(res, str):
                msg = "Attribute '{}' must be a string.".format(name)
                raise TypeError(msg)
        if res is unset:
            res = hyphen_name(cls.__name__)
        return res

    def get_setting(cls, name, *default):
        warn(_DEPRECATION_MESSAGE, DeprecationWarning, stacklevel=2)
        aux = len(default)
        if aux < 2:
            unset = object()
            default = default[0] if aux == 1 else unset
            res = cls.__settings__.get(name, default)
            if res is not unset:
                return res
            else:
                raise KeyError(name)
        else:
            msg = "get_setting() takes at most 3 arguments ({} given)"
            raise TypeError(msg.format(aux + 2))

    def set_setting(cls, name, value):
        warn(_DEPRECATION_MESSAGE, DeprecationWarning, stacklevel=2)
        cls.__settings__[name] = value

    def set_default_command(cls, cmd=None):
        """Default command is called when no one is specified.

        A command is detected when its name appears as the first command-line
        argument.

        To specify a default command, use this method with the command as a
        string (the command name) or the command class.

        If the command is specified, then the calling class is the selected
        one.

        For example::

            >>> Command.set_default_command('server')  # doctest: +SKIP
            >>> Server.set_default_command()           # doctest: +SKIP
            >>> Command.set_default_command(Server)    # doctest: +SKIP

        """
        warn(_DEPRECATION_MESSAGE, DeprecationWarning, stacklevel=2)
        if cls is Command:
            if cmd is not None:
                name = cmd if isinstance(cmd, str) else command_name(cmd)
            else:
                raise ValueError("missing command specification!")
        else:
            if cmd is None:
                name = command_name(cls)
            else:
                raise ValueError("redundant command specification", cls, cmd)
        Command.__settings__["default_command"] = name


@deprecated(_DEPRECATION_MESSAGE, category=None)
class Command(ABC, metaclass=CommandMeta):
    """Base for all commands."""

    __settings__: dict[str, Any] = {
        # 'default_command' : None
    }
    __registry_cache__: dict[str, Any] = {}

    def __str__(self):
        return command_name(type(self))

    def __repr__(self):
        return "<command: %s>" % command_name(type(self))

    @classproperty
    def registry(cls):
        """Obtain all registered commands."""
        # The `classproperty` descriptor adds a frame between the caller and this getter.
        warn(_DEPRECATION_MESSAGE, DeprecationWarning, stacklevel=3)
        return Command._get_registry()

    @staticmethod
    def _get_registry():
        res = Command.__registry_cache__
        if not res:
            Command._settle_cache(Command)
            assert res.pop(command_name(Command), None) is None
            Command._check_help()
        return res

    @abstractmethod
    def run(self, args=None):
        '''Must return a valid value for "sys.exit"'''
        raise NotImplementedError

    @staticmethod
    def _settle_cache(source, recursed=None):
        """Initialize '__registry_cache__'."""
        from xotl.tools.names import nameof

        if recursed is None:
            recursed = set()
        name = nameof(source, inner=True, full=True)
        if name not in recursed:
            recursed.add(name)
            sub_commands = type.__subclasses__(source)
            virtuals = getattr(source, "__subcommands_registry__", ())
            sub_commands.extend(virtuals)
            cmds = getattr(source, "__commands__", None)
            if cmds:
                from collections.abc import Iterable

                if not isinstance(cmds, Iterable):
                    cmds = cmds()
                sub_commands.extend(cmds)
            if sub_commands:
                for cmd in sub_commands:
                    Command._settle_cache(cmd, recursed=recursed)
            else:  # Only branch commands are OK to execute
                from types import FunctionType as ValidMethodType

                assert isinstance(source.run, ValidMethodType), "Invalid type %r for source %r" % (
                    type(source.run).__name__,
                    source,
                )
                Command.__registry_cache__[command_name(source)] = source
        else:
            raise ValueError('Reused class "%s"!' % name)

    @staticmethod
    def _check_help():
        """Check that correct help command is present."""
        name = _HELP_NAME
        hlp = Command.__registry_cache__[name]
        if hlp is not Help and not getattr(hlp, "__overwrite__", False):
            Command.__registry_cache__[name] = Help


@deprecated(_DEPRECATION_MESSAGE, category=None)
class Help(Command):
    """Show all commands.

    Define the class attribute `__order__` to sort commands in special command
    "help".

    Commands could define its help in the first line of a sequence of
    documentations until found:

      - command class,
      - "run" method,
      - definition module.

    This command could not be overwritten unless using the class attribute:

       __overwrite__ = True

    """

    __order__ = -9999

    @classmethod
    def get_arg_parser(cls):
        """This is an example on how to build local argument parser.

        Use class method "get

        """
        res = cls._arg_parser
        if not res:
            from argparse import ArgumentParser

            res = ArgumentParser()
            cls._arg_parser = res
        return res

    def run(self, args=[]):  # noqa: B006
        warn(_DEPRECATION_MESSAGE, DeprecationWarning, stacklevel=2)
        print('The most commonly used "%s" commands are:' % program_name())
        cmds = Command._get_registry()
        ordered = [(getattr(cmds[cmd], "__order__", 0), cmd) for cmd in cmds]
        ordered.sort()
        max_len = len(max(ordered, key=lambda x: len(x[1]))[1])
        for _, cmd in ordered:
            cmd_class = cmds[cmd]
            doc = self._strip_doc(cmd_class.__doc__)
            if not doc:
                doc = self._strip_doc(cmd_class.run.__doc__)
            if not doc:
                import sys

                mod_name = cmd_class.__module__
                module = sys.modules.get(mod_name, None)
                if module:
                    doc = self._strip_doc(module.__doc__)
                    doc = '"%s"' % (doc if doc else mod_name)
                else:
                    doc = '"%s"' % mod_name
            head = " " * 3 + cmd + " " * (2 + max_len - len(cmd))
            print(head, doc)

    @staticmethod
    def _strip_doc(doc):
        if doc:
            doc = str("%s" % doc).strip()
            return str(doc.split("\n")[0].strip(""""' \t\n\r"""))
        else:
            return ""


_HELP_NAME = command_name(Help)

if TYPE_CHECKING:
    # Served by the module `__getattr__`, so that reading it warns.
    HELP_NAME: Final[str] = _HELP_NAME

_INITIALIZING = False


def __getattr__(name):
    # A module-level constant can't warn on access by itself.
    if name == "HELP_NAME":
        warn(_DEPRECATION_MESSAGE, DeprecationWarning, stacklevel=2)
        return _HELP_NAME
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")


__all__ = (
    "Command",
    "CommandMeta",
    "HELP_NAME",
    "Help",
)
