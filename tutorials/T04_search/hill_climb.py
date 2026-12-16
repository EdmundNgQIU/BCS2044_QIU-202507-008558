"""T04 Part B: search in complex environments, local search by hill climbing.
Sometimes the path does not matter, only where you end up. Local search
keeps ONE current state and moves to a better neighbour until no
neighbour is better. It uses almost no memory, but it can get stuck.
"""
from dataclasses import dataclass, field

HEIGHTS = [2, 4, 7, 5, 3, 6, 9, 12, 10, 8, 9, 11, 15, 13, 6]
RESTART_STARTS = [0, 4, 9, 14]   # fixed "random" starts

@dataclass
class ClimbResult:
    path: list[int] = field(default_factory=list)
    peak: int = 0
    height: int = 0
    evaluations: int = 0

def neighbours(heights: list[int], post: int) -> list[int]:
    """The posts next to this one, left first. Done for you."""
    return [p for p in (post - 1, post + 1) if 0 <= p < len(heights)]

def hill_climb(heights: list[int], start: int) -> ClimbResult:
    """Steepest-ascent hill climbing from start."""
    current = start
    path = [start]
    evaluations = 0
    
    while len(path) <= len(heights):
        # 1. Get neighbours and count evaluations
        posts = neighbours(heights, current)
        evaluations += len(posts)
        
        # 2. Find the highest neighbour (max automatically picks the left one on a tie)
        best = max(posts, key=lambda p: heights[p])
        
        # 3. Stop if the best neighbour is not strictly higher than where we are
        if heights[best] <= heights[current]:
            break
            
        # 4. Move to the best neighbour
        current = best
        path.append(current)
        
    return ClimbResult(path, current, heights[current], evaluations)

def random_restart(heights: list[int], starts: list[int]) -> tuple[ClimbResult, int]:
    """Run hill_climb from every start and keep the highest peak found."""
    best_result = None
    total_evaluations = 0
    
    for start in starts:
        # Run the climb
        result = hill_climb(heights, start)
        
        # Add up all evaluations
        total_evaluations += result.evaluations
        
        # Keep the highest peak (if it's strictly higher than our current best)
        if best_result is None or result.height > best_result.height:
            best_result = result
            
    return best_result, total_evaluations

# ---------------------------------------------------------------------------
# Done for you. Read it, but you do not need to change it.
# ---------------------------------------------------------------------------
def report(label: str, result: ClimbResult) -> None:
    path = " -> ".join(str(p) for p in result.path)
    print(f"{label:<20} path {path:<22} stops at post {result.peak:>2} "
          f"(height {result.height:>2})   evaluations={result.evaluations}")

if __name__ == "__main__":
    for start in RESTART_STARTS:
        report(f"Climb from post {start}", hill_climb(HEIGHTS, start))
        
    best, total = random_restart(HEIGHTS, RESTART_STARTS)
    print()
    print(f"Random restart from {RESTART_STARTS}: best peak is post {best.peak} "
          f"(height {best.height}), total evaluations={total}")
    print(f"Highest post on the whole trail: {max(range(len(HEIGHTS)), key=lambda p: HEIGHTS[p])}")