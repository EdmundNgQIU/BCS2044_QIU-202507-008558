r"""T04 Part A: blind search on the Lecture 4 map (BFS and DFS).
... (docstring omitted for brevity) ...
"""
from collections import deque
from dataclasses import dataclass, field

# Each place lists its neighbours IN THIS ORDER, with the road length in km.
ROADS = {
    "Home":    {"Shop": 2,  "Park": 4},
    "Shop":    {"Home": 2,  "Park": 3,  "School": 6},
    "Park":    {"Home": 4,  "Shop": 3,  "Library": 1},
    "Library": {"Park": 1,  "School": 2},
    "School":  {"Shop": 6,  "Library": 2},
}

class RouteProblem:
    """The route problem in the five parts from the lecture. Done for you."""
    def __init__(self, roads: dict, start: str, goal: str):
        self.roads = roads
        self.initial_state = start              # 1. initial state
        self.goal = goal

    def actions(self, state: str) -> list[str]:  # 2. actions: drive to a neighbour
        return list(self.roads[state])

    def result(self, state: str, action: str) -> str:  # 3. transition model
        return action                           # "drive to Shop" puts you at Shop

    def goal_test(self, state: str) -> bool:     # 4. goal test
        return state == self.goal

    def step_cost(self, state: str, action: str) -> float:  # 5. path cost, one road
        return self.roads[state][action]

    def path_cost(self, path: list[str]) -> float:
        """Total km of a path such as ["Home", "Shop", "School"]."""
        return sum(self.step_cost(a, b) for a, b in zip(path, path[1:]))

@dataclass
class SearchResult:
    path: list[str] | None                         # e.g. ["Home", "Shop", "School"], or None
    visit_order: list[str] = field(default_factory=list)  # places in the order they were visited
    max_frontier: int = 0                          # the largest the frontier ever got

def bfs(problem: RouteProblem) -> SearchResult:
    """Breadth-first search. The frontier is a QUEUE of paths."""
    frontier = deque([[problem.initial_state]])  # a queue holding one path
    visited = set()
    visit_order = []
    max_frontier = len(frontier)
    
    while frontier:
        # TODO 1: take the OLDEST path from the frontier.
        path = frontier.popleft()
        
        # TODO 2: let state be the last place on that path.
        state = path[-1]
        # If state is in visited, `continue` (skip it).
        if state in visited:
            continue
            
        # TODO 3: add state to visited and append it to visit_order.
        visited.add(state)
        visit_order.append(state)
        
        # TODO 4: if problem.goal_test(state), return
        if problem.goal_test(state):
            return SearchResult(path, visit_order, max_frontier)
            
        # TODO 5: for each action in problem.actions(state):
        for action in problem.actions(state):
            child = problem.result(state, action)
            if child not in visited:
                frontier.append(path + [child])
                
        # TODO 6: update max_frontier with max(max_frontier, len(frontier)).
        max_frontier = max(max_frontier, len(frontier))
        
    return SearchResult(None, visit_order, max_frontier)  # frontier empty: no solution

def dfs(problem: RouteProblem) -> SearchResult:
    """Depth-first search. The frontier is a STACK of paths."""
    frontier = [[problem.initial_state]]  # a Python list used as a stack
    visited = set()
    visit_order = []
    max_frontier = len(frontier)
    
    while frontier:
        # Take the NEWEST path
        path = frontier.pop()
        
        state = path[-1]
        if state in visited:
            continue
            
        visited.add(state)
        visit_order.append(state)
        
        if problem.goal_test(state):
            return SearchResult(path, visit_order, max_frontier)
            
        # Loop over reversed actions so the FIRST neighbour ends up on top of the stack
        for action in reversed(problem.actions(state)):
            child = problem.result(state, action)
            if child not in visited:
                frontier.append(path + [child])
                
        max_frontier = max(max_frontier, len(frontier))
        
    return SearchResult(None, visit_order, max_frontier)

# ---------------------------------------------------------------------------
# Done for you. Read it, but you do not need to change it.
# ---------------------------------------------------------------------------
def report(name: str, problem: RouteProblem, result: SearchResult) -> None:
    print(f"{name}")
    print(f"  visit order : {' -> '.join(result.visit_order)}")
    print(f"  visits      : {len(result.visit_order)}")
    print(f"  max frontier: {result.max_frontier}")
    if result.path is None:
        print("  no path found")
    else:
        print(f"  path found  : {' -> '.join(result.path)}  ({problem.path_cost(result.path):g} km)")

if __name__ == "__main__":
    problem = RouteProblem(ROADS, "Home", "School")
    report("BFS", problem, bfs(problem))
    print()
    report("DFS", problem, dfs(problem))