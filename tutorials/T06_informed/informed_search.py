r"""T06 Part A: informed search on the Lecture 4 map (UCS, greedy best-first, A*).

The same map as T04, with one new piece of information: STRAIGHT_LINE, the
distance "as the crow flies" from each place to School. Shop looks very close
to School (2 km straight line) because a river runs between them, but the only
road from Shop to School is 6 km long. Market is a dead end next to Home.

        Shop ----6 km---- School
       /  |                 |
  2 km    3 km            2 km
     /    |                 |
  Home    |                 |
  |  \    |                 |
3 km 4 km |                 |
  |    \  |                 |
Market  Park ----1 km---- Library

In T04 the frontier was a queue (BFS) or a stack (DFS). Today it is a
PRIORITY QUEUE: the path with the LOWEST priority number leaves first.
  - uniform-cost search (UCS):  priority = g          (km so far)
  - greedy best-first search:   priority = h          (straight line still to go)
  - A* search:                  priority = g + h

You complete priority_search(), then the three small priority functions.

Run it:   python tutorials/T06_informed/informed_search.py
"""

import heapq
from dataclasses import dataclass, field

# Each place lists its neighbours IN THIS ORDER, with the road length in km.
ROADS = {
    "Home":    {"Shop": 2, "Park": 4, "Market": 3},
    "Market":  {"Home": 3},
    "Shop":    {"Home": 2, "Park": 3, "School": 6},
    "Park":    {"Home": 4, "Shop": 3, "Library": 1},
    "Library": {"Park": 1, "School": 2},
    "School":  {"Shop": 6, "Library": 2},
}

# h(n): straight-line km from each place to School. It never overestimates the
# real road distance, so it is ADMISSIBLE.
STRAIGHT_LINE = {"Home": 4, "Shop": 2, "Park": 3, "Library": 2, "School": 0, "Market": 7}


class RouteProblem:
    """The route problem from T04, unchanged. Done for you."""

    def __init__(self, roads: dict, start: str, goal: str):
        self.roads = roads
        self.initial_state = start
        self.goal = goal

    def actions(self, state: str) -> list[str]:
        return list(self.roads[state])

    def result(self, state: str, action: str) -> str:
        return action

    def goal_test(self, state: str) -> bool:
        return state == self.goal

    def step_cost(self, state: str, action: str) -> float:
        return self.roads[state][action]


@dataclass
class SearchResult:
    path: list[str] | None                              # e.g. ["Home", "Park", "Library", "School"]
    cost: float = 0                                     # total km of path (0 if no path)
    visit_order: list[str] = field(default_factory=list)  # places in the order they were visited
    max_frontier: int = 0                               # the largest the frontier ever got


def priority_search(problem: RouteProblem, priority) -> SearchResult:
    """The T04 search loop with a priority queue as the frontier.

    priority(g, state) returns the number used to order the frontier, where g
    is the km travelled so far on the path that ends at state. The SMALLEST
    number leaves the frontier first. On a tie, the path added first leaves first.

    Each frontier entry is a tuple (priority, order, g, path). heapq always pops
    the smallest tuple, so it compares priority first, then order (a counter
    that goes up by 1 for every entry pushed).
    """
    start = problem.initial_state
    order = 0
    frontier = [(priority(0, start), order, 0, [start])]
    visited = set()
    visit_order = []
    max_frontier = len(frontier)

    while frontier:
        # 1: pop the smallest entry from the priority queue.
        _, _, g, path = heapq.heappop(frontier)
        # 2: the state is the last place on the path; skip if already visited.
        state = path[-1]
        if state in visited:
            continue
        # 3: record this visit.
        visited.add(state)
        visit_order.append(state)
        # 4: goal test — the first time we pop the goal, its path is optimal.
        if problem.goal_test(state):
            return SearchResult(path, g, visit_order, max_frontier)
        # 5: expand every action to a new child and push it with its priority.
        for action in problem.actions(state):
            child = problem.result(state, action)
            if child not in visited:
                child_g = g + problem.step_cost(state, action)
                order += 1
                heapq.heappush(frontier, (priority(child_g, child), order, child_g, path + [child]))
        # 6: track how large the frontier ever got.
        max_frontier = max(max_frontier, len(frontier))

    return SearchResult(None, 0, visit_order, max_frontier)


def ucs_priority(h: dict):
    """Uniform-cost search ignores h: the priority is g, the km so far."""
    return lambda g, state: g


def greedy_priority(h: dict):
    """Greedy best-first ignores g: the priority is h[state], the estimate still to go."""
    return lambda g, state: h[state]


def astar_priority(h: dict):
    """A* adds both: the priority is g + h[state], the estimated total trip."""
    return lambda g, state: g + h[state]


# ---------------------------------------------------------------------------
# Done for you. Read it, but you do not need to change it.
# ---------------------------------------------------------------------------

def is_admissible(problem: RouteProblem, h: dict) -> bool:
    """True if h never overestimates the real cheapest km to the goal from any place."""
    true_cost = {}
    for place in problem.roads:
        sub = RouteProblem(problem.roads, place, problem.goal)
        true_cost[place] = priority_search(sub, lambda g, s: g).cost
    return all(h[place] <= true_cost[place] for place in problem.roads)


def report(name: str, result: SearchResult) -> None:
    print(f"{name}")
    print(f"  visit order : {' -> '.join(result.visit_order)}")
    print(f"  visits      : {len(result.visit_order)}")
    print(f"  max frontier: {result.max_frontier}")
    if result.path is None:
        print("  no path found")
    else:
        print(f"  path found  : {' -> '.join(result.path)}  ({result.cost:g} km)")


if __name__ == "__main__":
    problem = RouteProblem(ROADS, "Home", "School")
    h = STRAIGHT_LINE
    report("Uniform-cost search", priority_search(problem, ucs_priority(h)))
    print()
    report("Greedy best-first", priority_search(problem, greedy_priority(h)))
    print()
    report("A* search", priority_search(problem, astar_priority(h)))
    print()
    print(f"STRAIGHT_LINE is admissible: {is_admissible(problem, h)}")
