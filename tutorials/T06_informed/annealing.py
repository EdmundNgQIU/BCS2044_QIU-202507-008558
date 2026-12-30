"""T06 Part B: local search and optimisation, by simulated annealing.

The foggy trail from T04 again. Hill climbing from post 0 got stuck on the
small hill at post 2. Simulated annealing sometimes accepts a step DOWNHILL,
so it can walk off a small hill and find a bigger one.

    height
      15 |                                    #
      12 |                     #              #  #
       9 |                  #  #  #     #  #  #  #
       6 |       #       #  #  #  #  #  #  #  #  #  #
       3 |    #  #  #  #  #  #  #  #  #  #  #  #  #  #
         +----------------------------------------------
     post   0  1  2  3  4  5  6  7  8  9 10 11 12 13 14
   height   2  4  7  5  3  6  9 12 10  8  9 11 15 13  6

Each step of annealing:
  1. Pick ONE neighbour at random:  post = rng.choice(neighbours(heights, current))
  2. delta = heights[post] - heights[current]   (positive means uphill)
  3. If delta >= 0, move there.
     Otherwise draw r = rng.random() and move there only if r < accept_probability(delta, T).
  4. Cool down: T = T * cooling.
  5. Remember the best post seen so far.

The temperature T starts high (many downhill steps accepted) and falls, so
the search explores first and settles down later.

You complete accept_probability() and anneal().

Run it:   python tutorials/T06_informed/annealing.py
"""

import math
import random
from dataclasses import dataclass, field

HEIGHTS = [2, 4, 7, 5, 3, 6, 9, 12, 10, 8, 9, 11, 15, 13, 6]


@dataclass
class AnnealResult:
    best_post: int = 0                                 # the highest post seen during the run
    best_height: int = 0                               # HEIGHTS at best_post
    final_post: int = 0                                # where the walker stood at the end
    downhill_moves: int = 0                            # how many downhill steps were accepted
    path: list[int] = field(default_factory=list)      # every post stood on, start first


def neighbours(heights: list[int], post: int) -> list[int]:
    """The posts next to this one, left first. Done for you (same as T04)."""
    return [p for p in (post - 1, post + 1) if 0 <= p < len(heights)]


def accept_probability(delta: float, temperature: float) -> float:
    """The chance of accepting a move whose change in height is delta.

    - delta >= 0 (uphill or flat): always accept, return 1.0
    - delta < 0 (downhill): return math.exp(delta / temperature)
    - if temperature <= 0, a downhill move is never accepted: return 0.0
    """
    # Uphill or flat: always accept.
    if delta >= 0:
        return 1.0
    # A temperature of 0 (or below) freezes the walk: downhill never accepted.
    if temperature <= 0:
        return 0.0
    # Downhill at a positive temperature: the Boltzmann-style probability.
    return math.exp(delta / temperature)


def anneal(heights: list[int], start: int, temperature: float, cooling: float,
           steps: int, seed: int) -> AnnealResult:
    """Simulated annealing for a fixed number of steps.

    Use rng = random.Random(seed) for EVERY random choice, in the order given
    in the docstring at the top, so that everyone gets the same walk.
    """
    rng = random.Random(seed)
    current = start
    best = start
    downhill_moves = 0
    path = [start]

    for _ in range(steps):
        # 1: pick ONE random neighbour.
        post = rng.choice(neighbours(heights, current))
        # 2: change in height (positive means uphill).
        delta = heights[post] - heights[current]
        # 3: accept uphill/flat always; downhill only with probability exp(delta/T).
        #    rng.random() is drawn ONLY for a downhill step, so the reference
        #    walk stays identical for everyone.
        if delta >= 0:
            current = post
        else:
            r = rng.random()
            if r < accept_probability(delta, temperature):
                current = post
                downhill_moves += 1
        # 4: record the post we stood on, even if we did not move.
        path.append(current)
        # 5: remember the best post seen so far.
        if heights[current] > heights[best]:
            best = current
        # 6: cool down.
        temperature = temperature * cooling

    return AnnealResult(best, heights[best], current, downhill_moves, path)


# ---------------------------------------------------------------------------
# Done for you. Read it, but you do not need to change it.
# ---------------------------------------------------------------------------

def report(label: str, r: AnnealResult) -> None:
    print(f"{label:<34} best post {r.best_post:>2} (height {r.best_height:>2})   "
          f"ends at post {r.final_post:>2}   downhill moves {r.downhill_moves}")


if __name__ == "__main__":
    print("Probability of accepting a step 3 m down:")
    for t in (10, 5, 2, 1, 0.5):
        print(f"  T = {t:<4}  p = {accept_probability(-3, t):.3f}")
    print()
    report("Almost frozen (T=0.01), from 0", anneal(HEIGHTS, 0, 0.01, 0.98, 400, seed=1))
    for seed in (1, 2, 3, 4):
        report(f"Annealing (T=12), from 0, seed {seed}", anneal(HEIGHTS, 0, 12, 0.98, 400, seed))
