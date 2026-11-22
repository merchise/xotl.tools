`xotl.tools.future.threading`:mod: - Higher-level threading interface
=====================================================================

.. module:: xotl.tools.future.threading

.. autofunction:: async_call

.. autofunction:: sync_call

Migration guidance
==================

This module was written before Python had ``async``/``await``.  The entire module is deprecated
since 3.6.0, without a promised removal version.  Its functions keep their existing signatures and
behavior, and emit a `DeprecationWarning`:class: when called.

For concurrent I/O, prefer native coroutines with `asyncio`:mod:, using `asyncio.to_thread`:func:
for blocking functions.  To run blocking functions in threads, use `concurrent.futures`:mod:.

- Replace `async_call`:func: with ``executor.submit(func, *args, **kwargs)`` on a
  `~concurrent.futures.ThreadPoolExecutor`:class:, with
  `~concurrent.futures.Future.add_done_callback`:meth: instead of `callback` and `onerror`; or a
  plain ``threading.Thread(target=func, args=args, kwargs=kwargs, daemon=True)``.  Wait on the
  returned `~concurrent.futures.Future`:class: instead of the returned `~threading.Event`:class:.

  ``async_call`` silently discards exceptions when `onerror` is not given; a ``Future`` keeps the
  exception, and `~concurrent.futures.Future.result`:meth: raises it.

- Replace `sync_call`:func: with a loop over `~concurrent.futures.as_completed`:func:.  The loop
  runs in the calling thread, so the callback needs no lock:

  .. code-block:: python

     from concurrent.futures import ThreadPoolExecutor, TimeoutError, as_completed

     executor = ThreadPoolExecutor(max_workers=len(funcs))
     futures = [executor.submit(func) for func in funcs]
     try:
         for future in as_completed(futures, timeout=timeout):
             if future.exception() is None:
                 callback(future.result())
     except TimeoutError:
         pass
     finally:
         executor.shutdown(wait=False, cancel_futures=True)

  Like ``sync_call``, this ignores failed functions and, on timeout, returns without waiting for
  the functions still running.  Unlike ``sync_call``'s daemon threads, the executor's threads are
  joined when the interpreter exits.  Prefer handling failures and the timeout explicitly instead
  of ignoring them.
