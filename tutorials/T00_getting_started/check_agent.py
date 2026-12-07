"""Checks for T00 Question 2. Run:  python tutorials/T00_getting_started/check_agent.py"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from agent import reflex_vacuum_agent  # noqa: E402

CASES = [
    (("A", "Dirty"), "Suck"),
    (("A", "Clean"), "Right"),
    (("B", "Dirty"), "Suck"),
    (("B", "Clean"), "Left"),
]


def main() -> None:
    passed = 0
    for percept, expected in CASES:
        try:
            got = reflex_vacuum_agent(*percept)
        except NotImplementedError:
            print("reflex_vacuum_agent is not complete yet. Open agent.py and finish the TODO.")
            sys.exit(1)
        ok = got == expected
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  percept={percept}  expected={expected!r}  got={got!r}")
    print(f"\n{passed} of {len(CASES)} checks passed.")
    sys.exit(0 if passed == len(CASES) else 1)


if __name__ == "__main__":
    main()
