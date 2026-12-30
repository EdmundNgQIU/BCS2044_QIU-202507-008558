"""Checks for T06 Question 4. Run:  python tutorials/T06_informed/check_annealing.py"""

import math
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))

from annealing import HEIGHTS, accept_probability, anneal  # noqa: E402

results = []


def check(name: str, ok: bool, detail: str = "") -> None:
    results.append(ok)
    print(f"{'PASS' if ok else 'FAIL'}  {name}" + (f"\n      {detail}" if detail and not ok else ""))


def attempt(func, *args):
    """Call func, stopping with a clear message if it is still a TODO."""
    try:
        return func(*args)
    except NotImplementedError as error:
        print(f"{error}: finish its TODO parts in annealing.py.")
        sys.exit(1)


def close(a: float, b: float) -> bool:
    return abs(a - b) < 1e-6


# accept_probability
check("uphill is always accepted (p = 1)", attempt(accept_probability, 2, 5) == 1.0)
check("flat is always accepted (p = 1)", attempt(accept_probability, 0, 5) == 1.0)
check("downhill at temperature 0 is never accepted (p = 0)", attempt(accept_probability, -3, 0) == 0.0)
p = attempt(accept_probability, -3, 10)
check("3 m down at T = 10 gives about 0.741", close(p, math.exp(-0.3)), f"got {p}")
p = attempt(accept_probability, -3, 1)
check("3 m down at T = 1 gives about 0.050", close(p, math.exp(-3)), f"got {p}")
check("a hotter temperature accepts more often",
      attempt(accept_probability, -4, 8) > attempt(accept_probability, -4, 2))

# anneal on the T04 trail
frozen = attempt(anneal, HEIGHTS, 0, 0.01, 0.98, 400, 1)
check("almost frozen, it behaves like hill climbing: stuck at post 2",
      frozen.best_post == 2 and frozen.downhill_moves == 0, f"got best post {frozen.best_post}")
check("the path records the start and every step (401 posts for 400 steps)",
      len(frozen.path) == 401 and frozen.path[0] == 0, f"got {len(frozen.path)} posts")

hot = attempt(anneal, HEIGHTS, 0, 12, 0.98, 400, 1)
check("hot start, seed 1: escapes post 2 and reaches the top, post 12",
      hot.best_post == 12 and hot.best_height == 15, f"got best post {hot.best_post}")
check("seed 1 matches the reference walk (38 downhill moves, ends at post 12)",
      hot.downhill_moves == 38 and hot.final_post == 12,
      f"got {hot.downhill_moves} downhill moves, ends at {hot.final_post}. "
      "Call rng.choice and rng.random exactly as the docstring says.")
check("best_height is the highest post on the path",
      hot.best_height == max(HEIGHTS[x] for x in hot.path), "best was not updated on every step")

wander = attempt(anneal, HEIGHTS, 0, 12, 0.98, 400, 2)
check("seed 2 remembers post 12 even though it ends back at post 2",
      wander.best_post == 12 and wander.final_post == 2,
      f"got best {wander.best_post}, final {wander.final_post}")

tops = sum(attempt(anneal, HEIGHTS, 0, 12, 0.98, 400, s).best_height == 15 for s in range(1, 11))
check("seeds 1 to 10: the top is found 8 times out of 10", tops == 8, f"got {tops} out of 10")

trail = [1, 3, 2, 6, 4, 8, 9, 7]
r = attempt(anneal, trail, 0, 5, 0.97, 200, 1)
check("works on a different trail too (finds post 6, height 9)", r.best_post == 6 and r.best_height == 9,
      f"got post {r.best_post}")

print(f"\n{sum(results)} of {len(results)} checks passed.")
sys.exit(0 if all(results) else 1)
