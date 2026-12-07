"""Checks for T01 Question 3. Run:  python tutorials/T01_intelligent_agents/check_model_based_agent.py"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from model_based_agent import ModelBasedVacuumAgent  # noqa: E402

# Each scenario is a fresh agent and a sequence of (percept, expected action).
SCENARIOS = {
    "Dirty square is cleaned": [(("A", "Dirty"), "Suck")],
    "Moves on while B is unknown": [(("A", "Clean"), "Right")],
    "Cleans A, moves, finds B clean, stops": [
        (("A", "Dirty"), "Suck"),
        (("A", "Clean"), "Right"),
        (("B", "Clean"), "NoOp"),
    ],
    "Starts in B, cleans both, stops": [
        (("B", "Dirty"), "Suck"),
        (("B", "Clean"), "Left"),
        (("A", "Dirty"), "Suck"),
        (("A", "Clean"), "NoOp"),
    ],
}


def main() -> None:
    passed = 0
    for name, steps in SCENARIOS.items():
        agent = ModelBasedVacuumAgent()
        ok = True
        detail = ""
        for percept, expected in steps:
            try:
                got = agent.act(*percept)
            except NotImplementedError:
                print("ModelBasedVacuumAgent.act is not complete yet. Finish the TODO in model_based_agent.py.")
                sys.exit(1)
            if got != expected:
                ok = False
                detail = f"  at percept={percept} expected={expected!r} got={got!r}"
                break
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  {name}{detail}")
    print(f"\n{passed} of {len(SCENARIOS)} checks passed.")
    sys.exit(0 if passed == len(SCENARIOS) else 1)


if __name__ == "__main__":
    main()
