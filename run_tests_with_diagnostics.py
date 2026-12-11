#!/usr/bin/env python3
"""Run the unittest suite with periodic thread dumps for stalled CI diagnosis."""

import faulthandler
import sys
import unittest


STACK_DUMP_INTERVAL_SECONDS = 120


def main() -> int:
    faulthandler.enable()
    faulthandler.dump_traceback_later(
        STACK_DUMP_INTERVAL_SECONDS,
        repeat=True,
        file=sys.stderr,
    )
    try:
        suite = unittest.defaultTestLoader.discover("tests")
        result = unittest.TextTestRunner(verbosity=2).run(suite)
        return 0 if result.wasSuccessful() else 1
    finally:
        faulthandler.cancel_dump_traceback_later()


if __name__ == "__main__":
    raise SystemExit(main())
