"""Checks for T04 Question 2. Run:  python tutorials/T04_search/check_route_search.py"""

import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))

from route_search import ROADS, RouteProblem, bfs, dfs  # noqa: E402

results = []


def check(name: str, ok: bool, detail: str = "") -> None:
    results.append(ok)
    print(f"{'PASS' if ok else 'FAIL'}  {name}" + (f"\n      {detail}" if detail and not ok else ""))


def attempt(func, *args):
    """Call func, stopping with a clear message if it is still a TODO."""
    try:
        return func(*args)
    except NotImplementedError:
        print(f"{func.__name__} is not complete yet. Finish its TODO parts in route_search.py.")
        sys.exit(1)


# The tree from Lecture 4, Example question 2. Children are listed left to right.
LECTURE_TREE = {
    "S": {"A": 1, "B": 1, "C": 1},
    "A": {"S": 1, "D": 1, "E": 1},
    "B": {"S": 1, "F": 1},
    "C": {"S": 1, "G": 1},
    "D": {"A": 1, "H": 1},
    "E": {"A": 1},
    "F": {"B": 1},
    "G": {"C": 1},
    "H": {"D": 1},
}

# A map where the goal cannot be reached.
ISLAND = {
    "Home": {"Shop": 2},
    "Shop": {"Home": 2},
    "Island": {},
}

tree = RouteProblem(LECTURE_TREE, "S", "G")
b = attempt(bfs, tree)
d = attempt(dfs, tree)
check("BFS visits the lecture tree in order S A B C D E F G",
      b.visit_order == list("SABCDEFG"), f"got {' '.join(b.visit_order)}")
check("DFS visits the lecture tree in order S A D H E B F C G",
      d.visit_order == list("SADHEBFCG"), f"got {' '.join(d.visit_order)}")
check("BFS returns the path S C G", b.path == ["S", "C", "G"], f"got {b.path}")
check("DFS returns the path S C G", d.path == ["S", "C", "G"], f"got {d.path}")

route = RouteProblem(ROADS, "Home", "School")
b = attempt(bfs, route)
d = attempt(dfs, route)
check("BFS on the map visits Home Shop Park School",
      b.visit_order == ["Home", "Shop", "Park", "School"], f"got {b.visit_order}")
check("BFS on the map finds Home Shop School",
      b.path == ["Home", "Shop", "School"], f"got {b.path}")
check("DFS on the map visits Home Shop Park Library School",
      d.visit_order == ["Home", "Shop", "Park", "Library", "School"], f"got {d.visit_order}")
check("DFS on the map finds Home Shop Park Library School",
      d.path == ["Home", "Shop", "Park", "Library", "School"], f"got {d.path}")
check("Both searches record the largest frontier (3 on this map)",
      b.max_frontier == 3 and d.max_frontier == 3,
      f"BFS {b.max_frontier}, DFS {d.max_frontier}")

start_is_goal = RouteProblem(ROADS, "Home", "Home")
for name, search in (("BFS", bfs), ("DFS", dfs)):
    r = attempt(search, start_is_goal)
    check(f"{name} stops at once when the start is the goal", r.path == ["Home"], f"got {r.path}")

lost = RouteProblem(ISLAND, "Home", "Island")
for name, search in (("BFS", bfs), ("DFS", dfs)):
    r = attempt(search, lost)
    check(f"{name} returns path None when the goal cannot be reached",
          r.path is None and sorted(r.visit_order) == ["Home", "Shop"], f"got {r.path}, visited {r.visit_order}")

print(f"\n{sum(results)} of {len(results)} checks passed.")
sys.exit(0 if all(results) else 1)
