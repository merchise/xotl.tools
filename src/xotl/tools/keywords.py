#!/usr/bin/env python
# -*- coding: utf-8 -*-
# ---------------------------------------------------------------------
# Copyright (c) Merchise Autrement [~º/~] and Contributors
# All rights reserved.
#
# This is free software; you can do what the LICENCE file allows you to.
#

"""Tools for manage Python keywords as names.

Reserved Python keywords can't be used as attribute names, so this module
functions use the convention of rename the name using an underscore as
suffix when a reserved keyword is used as name.

.. deprecated:: 3.6.0
   This entire module is deprecated.  Use `keyword.iskeyword`:func: directly where
   keyword names need special treatment.  No removal version is promised.

"""

from typing_extensions import deprecated


@deprecated("xotl.tools.keywords.suffix_kwd is deprecated; use keyword.iskeyword instead.")
def suffix_kwd(name):
    """Add an underscore suffix if name if a Python keyword."""
    from keyword import iskeyword

    return "{}_".format(name) if iskeyword(name) else name


@deprecated("xotl.tools.keywords.org_kwd is deprecated; use keyword.iskeyword instead.")
def org_kwd(name):
    """Remove the underscore suffix if name starts with a Python keyword."""
    from keyword import iskeyword

    if name.endswith("_"):
        res = name[:-1]
        return res if iskeyword(res) else name
    else:
        return name


@deprecated("xotl.tools.keywords.getkwd is deprecated; use keyword.iskeyword instead.")
def getkwd(obj, name, default=None):
    """Like `getattr` but taking into account Python keywords."""
    return getattr(obj, suffix_kwd(name), default)


@deprecated("xotl.tools.keywords.setkwd is deprecated; use keyword.iskeyword instead.")
def setkwd(obj, name, value):
    """Like `setattr` but taking into account Python keywords."""
    setattr(obj, suffix_kwd(name), value)


@deprecated("xotl.tools.keywords.delkwd is deprecated; use keyword.iskeyword instead.")
def delkwd(obj, name):
    """Like `delattr` but taking into account Python keywords."""
    delattr(obj, suffix_kwd(name))


@deprecated("xotl.tools.keywords.kwd_getter is deprecated; use keyword.iskeyword instead.")
def kwd_getter(obj):
    """partial(getkwd, obj)"""
    from functools import partial

    return partial(getkwd, obj)


@deprecated("xotl.tools.keywords.kwd_setter is deprecated; use keyword.iskeyword instead.")
def kwd_setter(obj):
    """partial(setkwd, obj)"""
    from functools import partial

    return partial(setkwd, obj)


@deprecated("xotl.tools.keywords.kwd_deleter is deprecated; use keyword.iskeyword instead.")
def kwd_deleter(obj):
    """partial(delkwd, obj)"""
    from functools import partial

    return partial(delkwd, obj)


__all__ = (
    "delkwd",
    "getkwd",
    "kwd_deleter",
    "kwd_getter",
    "kwd_setter",
    "org_kwd",
    "setkwd",
    "suffix_kwd",
)
