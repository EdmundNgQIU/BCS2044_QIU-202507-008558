"""Checks for T04 Question 4. Run:  python tutorials/T04_search/check_hill_climb.py"""

import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))

from hill_climb import HEIGHTS, RESTART_STARTS, hill_climb, random_restart  # noqa: E402

results = []


def check(name: str, ok: bool, detail: str = "") -> None:
    results.append(ok)
    print(f"{'PASS' if ok else 'FAIL'}  {name}" + (f"\n      {detail}" if detail and not ok else ""))


def attempt(func, *args):
    """Call func, stopping with a clear message if it is still a TODO."""
    try:
        return func(*args)
    except NotImplementedError:
        print(f"{func.__name__} is not complete yet. Finish its TODO parts in hill_climb.py.")
        sys.exit(1)


# hill_climb on the trail
cases = [
    # start, path, peak, evaluations
    (0, [0, 1, 2], 2, 5),
    (4, [4, 5, 6, 7], 7, 8),
    (9, [9, 8, 7], 7, 6),
    (14, [14, 13, 12], 12, 5),
]
for start, path, peak, evals in cases:
    r = attempt(hill_climb, HEIGHTS, start)
    check(f"climb from post {start} follows {path} and stops at post {peak}",
          r.path == path and r.peak == peak and r.height == HEIGHTS[peak], f"got path {r.path}, peak {r.peak}")
    check(f"  ...and counts {evals} evaluations", r.evaluations == evals, f"got {r.evaluations}")

r = attempt(hill_climb, HEIGHTS, 12)
check("a climb that starts on the top stays there", r.path == [12] and r.peak == 12, f"got {r.path}")

r = attempt(hill_climb, [5, 3, 5], 1)
check("on a tie it moves to the LEFT neighbour", r.path == [1, 0], f"got {r.path}")

r = attempt(hill_climb, [4, 4, 4], 1)
check("on flat ground (a plateau) it does not move", r.path == [1] and r.evaluations == 2,
      f"got path {r.path}, evaluations {r.evaluations}")

# random_restart
best, total = attempt(random_restart, HEIGHTS, RESTART_STARTS)
check("random restart from 0, 4, 9 and 14 finds the top, post 12",
      best.peak == 12 and best.height == 15, f"got post {best.peak}")
check("random restart adds up the evaluations of all four climbs (24)", total == 24, f"got {total}")

best, total = attempt(random_restart, HEIGHTS, [0])
check("random restart with one start is just hill climbing", best.peak == 2 and total == 5,
      f"got post {best.peak}, total {total}")

best, total = attempt(random_restart, [5, 1, 5], [0, 2])
check("on equal peaks random restart keeps the earlier one", best.peak == 0 and total == 2,
      f"got post {best.peak}, total {total}")

trail = [1, 3, 2, 6, 4, 8, 9, 7]
best, total = attempt(random_restart, trail, [0, 4])
check("random restart works on a different trail too", best.peak == 6 and best.height == 9,
      f"got post {best.peak}")

print(f"\n{sum(results)} of {len(results)} checks passed.")
sys.exit(0 if all(results) else 1)
