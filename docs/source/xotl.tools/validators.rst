`xotl.tools.validators`:mod: -- value validators
================================================

.. automodule:: xotl.tools.validators
   :members:

Migration guidance
==================

The functions in this module are deprecated since 3.6.0, without a promised removal version.  They
keep their existing behavior, and emit a `DeprecationWarning`:class: when called.  The identifier
validators in `xotl.tools.validators.identifiers`:mod: are not deprecated; import them from that
module rather than from this package.

Use `Pydantic <https://docs.pydantic.dev/>`_ to validate data, or explicit checks that raise an
exception:

- Replace `check`:func: and `ok`:func: with an explicit test that raises `ValueError`:class:, or
  with a Pydantic type and `pydantic.TypeAdapter`.

- Replace `predicate`:func: and `is_type`:func: with an ordinary function, or with a Pydantic
  annotated type such as ``Annotated[int, Field(gt=0, le=120)]``.

- Replace `check_no_extra_kwargs`:func: with explicit keyword-only parameters; Python itself raises
  `TypeError`:class: for unexpected keyword arguments.

Predicates such as the identifier validators can be used with Pydantic's ``AfterValidator``.
Since ``AfterValidator`` uses the function's return value as the validated value, wrap the
predicate in a function that returns the value or raises `ValueError`:class:; passing the predicate
directly would replace the value with ``True`` or ``False``:

.. code-block:: python

   from typing import Annotated

   from pydantic import AfterValidator

   from xotl.tools.validators.identifiers import is_valid_identifier


   def identifier(value: str) -> str:
       if not is_valid_identifier(value):
           raise ValueError(f"{value!r} is not a valid identifier")
       return value


   Identifier = Annotated[str, AfterValidator(identifier)]

Contents:

.. toctree::
   :maxdepth: 1
   :glob:

   validators/*
