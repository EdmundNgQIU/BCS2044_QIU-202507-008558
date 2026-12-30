"""Checks for T06 Question 2. Run:  python tutorials/T06_informed/check_informed_search.py"""

import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))

from informed_search import (ROADS, STRAIGHT_LINE, RouteProblem, astar_priority,  # noqa: E402
                             greedy_priority, is_admissible, priority_search, ucs_priority)

results = []


def check(name: str, ok: bool, detail: str = "") -> None:
    results.append(ok)
    print(f"{'PASS' if ok else 'FAIL'}  {name}" + (f"\n      {detail}" if detail and not ok else ""))


def attempt(func, *args):
    """Call func, stopping with a clear message if it is still a TODO."""
    try:
        return func(*args)
    except NotImplementedError as error:
        print(f"{error}: finish its TODO parts in informed_search.py.")
        sys.exit(1)


h = STRAIGHT_LINE

# The three priority functions
ucs = attempt(ucs_priority, h)
greedy = attempt(greedy_priority, h)
astar = attempt(astar_priority, h)
check("ucs_priority gives g (5 km so far at Shop gives 5)", ucs(5, "Shop") == 5, f"got {ucs(5, 'Shop')}")
check("greedy_priority gives h (at Shop gives 2, whatever g is)", greedy(5, "Shop") == 2, f"got {greedy(5, 'Shop')}")
check("astar_priority gives g + h (5 km so far at Shop gives 7)", astar(5, "Shop") == 7, f"got {astar(5, 'Shop')}")

# The map from Lecture 6
route = RouteProblem(ROADS, "Home", "School")
r = attempt(priority_search, route, ucs)
check("UCS finds Home Park Library School, 7 km",
      r.path == ["Home", "Park", "Library", "School"] and r.cost == 7, f"got {r.path}, {r.cost} km")
check("UCS visits Home Shop Market Park Library School",
      r.visit_order == ["Home", "Shop", "Market", "Park", "Library", "School"], f"got {r.visit_order}")
r = attempt(priority_search, route, greedy)
check("Greedy finds Home Shop School, 8 km (fast but not cheapest)",
      r.path == ["Home", "Shop", "School"] and r.cost == 8, f"got {r.path}, {r.cost} km")
check("Greedy visits only Home Shop School", r.visit_order == ["Home", "Shop", "School"], f"got {r.visit_order}")
r = attempt(priority_search, route, astar)
check("A* finds Home Park Library School, 7 km",
      r.path == ["Home", "Park", "Library", "School"] and r.cost == 7, f"got {r.path}, {r.cost} km")
check("A* never visits the dead end Market",
      r.visit_order == ["Home", "Shop", "Park", "Library", "School"], f"got {r.visit_order}")
check("The largest frontier is recorded (4 on this map)", r.max_frontier == 4, f"got {r.max_frontier}")

# A graph you have not seen
other = {"S": {"A": 1, "B": 4}, "A": {"S": 1, "B": 2, "C": 5},
         "B": {"S": 4, "A": 2, "C": 1, "G": 6}, "C": {"A": 5, "B": 1, "G": 3}, "G": {"B": 6, "C": 3}}
other_h = {"S": 6, "A": 5, "B": 3, "C": 2, "G": 0}
p = RouteProblem(other, "S", "G")
r = attempt(priority_search, p, astar_priority(other_h))
check("A* is cheapest on a new graph (S A B C G, cost 7)", r.path == list("SABCG") and r.cost == 7,
      f"got {r.path}, {r.cost}")
r = attempt(priority_search, p, greedy_priority(other_h))
check("Greedy is not cheapest on the new graph (S B G, cost 10)", r.path == list("SBG") and r.cost == 10,
      f"got {r.path}, {r.cost}")

# Edge cases
start_is_goal = RouteProblem(ROADS, "School", "School")
r = attempt(priority_search, start_is_goal, astar)
check("Search stops at once when the start is the goal", r.path == ["School"] and r.cost == 0, f"got {r.path}")
island = RouteProblem({"Home": {"Shop": 2}, "Shop": {"Home": 2}, "Island": {}}, "Home", "Island")
r = attempt(priority_search, island, lambda g, s: g)
check("Path None when the goal cannot be reached", r.path is None, f"got {r.path}")

# Admissibility (uses your priority_search)
check("STRAIGHT_LINE is admissible", attempt(is_admissible, route, h) is True)
check("A heuristic that says Shop is 9 km away is not admissible",
      attempt(is_admissible, route, {**h, "Shop": 9}) is False)

print(f"\n{sum(results)} of {len(results)} checks passed.")
sys.exit(0 if all(results) else 1)
