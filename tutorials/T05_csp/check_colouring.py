"""Checks for T05 Question 2. Run:  python tutorials/T05_csp/check_colouring.py"""

import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))

from colouring import COLOURS, LECTURE_RULE, NEIGHBOURS, REGIONS, consistent, filter_domains, solve  # noqa: E402

results = []


def check(name: str, ok: bool, detail: str = "") -> None:
    results.append(ok)
    print(f"{'PASS' if ok else 'FAIL'}  {name}" + (f"\n      {detail}" if detail and not ok else ""))


def attempt(func, *args, **kwargs):
    """Call func, stopping with a clear message if it is still a TODO."""
    try:
        return func(*args, **kwargs)
    except NotImplementedError as error:
        print(f"{error}: finish its TODO parts in colouring.py.")
        sys.exit(1)


def valid(assignment: dict, must_be: dict) -> bool:
    """True if a full assignment keeps rules R1 and R2."""
    if sorted(assignment) != sorted(REGIONS) or any(c not in COLOURS for c in assignment.values()):
        return False
    if any(assignment[r] == assignment[n] for r in REGIONS for n in NEIGHBOURS[r]):
        return False
    return all(assignment[r] == c for r, c in must_be.items())


# consistent()
check("consistent allows any colour on an empty map",
      attempt(consistent, "A", "Red", {}, {}) is True)
check("consistent rejects a colour already used by a neighbour (R1)",
      attempt(consistent, "B", "Red", {"A": "Red"}, {}) is False)
check("consistent ignores regions that do not touch (A and C)",
      attempt(consistent, "C", "Red", {"A": "Red", "B": "Maroon"}, {}) is True)
check("consistent rejects a colour the must_be rule forbids (R2)",
      attempt(consistent, "D", "Maroon", {}, {"D": "Red"}) is False)
check("consistent does not change the assignment",
      (lambda a: (attempt(consistent, "B", "Maroon", a, {}), a == {"A": "Red"})[1])({"A": "Red"}))

# filter_domains()
f = attempt(filter_domains, {"D": "Red"})
check("filter_domains keeps only Red for D and both colours elsewhere",
      f == {"A": ["Red", "Maroon"], "B": ["Red", "Maroon"], "C": ["Red", "Maroon"], "D": ["Red"]}, f"got {f}")
f = attempt(filter_domains, {"D": "Blue"})
check("filter_domains leaves [] for a colour that does not exist", f.get("D") == [], f"got {f}")

# backtrack() through solve()
cases = [
    # label, must_be, prefilter, feasible, nodes
    ("lecture rule, baseline", LECTURE_RULE, False, True, 12),
    ("lecture rule, with filter", LECTURE_RULE, True, True, 11),
    ("B must be Maroon, baseline", {"B": "Maroon"}, False, True, 6),
    ("A and D Red, baseline (no solution)", {"A": "Red", "D": "Red"}, False, False, 8),
    ("A and D Red, with filter (no solution)", {"A": "Red", "D": "Red"}, True, False, 6),
]
for label, must_be, prefilter, feasible, nodes in cases:
    r = attempt(solve, must_be, prefilter=prefilter)
    if feasible:
        check(f"{label}: finds a valid colouring", r.feasible and valid(r.assignment, must_be),
              f"got feasible={r.feasible}, {r.assignment}")
    else:
        check(f"{label}: reports no solution", not r.feasible and r.assignment == {},
              f"got feasible={r.feasible}, {r.assignment}")
    check(f"  ...and counts {nodes} nodes", r.nodes_expanded == nodes, f"got {r.nodes_expanded}")

r = attempt(solve, LECTURE_RULE)
check("baseline returns the lecture answer A=Maroon B=Red C=Maroon D=Red",
      r.assignment == {"A": "Maroon", "B": "Red", "C": "Maroon", "D": "Red"}, f"got {r.assignment}")

print(f"\n{sum(results)} of {len(results)} checks passed.")
sys.exit(0 if all(results) else 1)
