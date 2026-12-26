"""T05: backtracking, our baseline solver (DFS over partial assignments).

The four-region map from Lecture 4:

    +-----+-----+
    |  A  |  B  |       A touches B and D
    +-----+-----+       B touches A and C
    |  D  |  C  |       C touches B and D
    +-----+-----+       D touches A and C   (A and C do not touch, nor B and D)

Formulated as a constraint satisfaction problem (CSP):
  Variables   A, B, C, D, filled in that order
  Domains     "Red" or "Maroon", tried in that order
  Rules       R1  regions that touch have different colours
              R2  a region named in must_be gets exactly that colour

A partial assignment is a dict such as {"A": "Red", "B": "Maroon"}.
Backtracking fills one region at a time, checks the rules at once, and
undoes the last choice when nothing fits.

You complete consistent(), backtrack() and filter_domains().

Run it:   python tutorials/T05_csp/colouring.py
"""

from dataclasses import dataclass, field

REGIONS = ["A", "B", "C", "D"]          # the order to fill them in
COLOURS = ["Red", "Maroon"]             # the order to try values in
NEIGHBOURS = {
    "A": ["B", "D"],
    "B": ["A", "C"],
    "C": ["B", "D"],
    "D": ["A", "C"],
}
LECTURE_RULE = {"D": "Red"}             # the extra rule used in the lecture


@dataclass
class ColourResult:
    feasible: bool
    assignment: dict = field(default_factory=dict)   # the full colouring, if feasible
    nodes_expanded: int = 0                           # every value TRIED counts as one node
    reason: str = ""                                  # when infeasible, names the rule


def consistent(region: str, colour: str, assignment: dict, must_be: dict) -> bool:
    """True if giving region this colour breaks no rule, given what is already filled.

    Only compare with regions that are ALREADY in assignment. Empty regions
    cannot break a rule yet.
    """
    # R2: a region pinned by must_be may only take that exact colour.
    if region in must_be and colour != must_be[region]:
        return False
    # R1: no already-coloured neighbour may share this colour.
    for neighbour in NEIGHBOURS[region]:
        if assignment.get(neighbour) == colour:
            return False
    return True


def backtrack(assignment: dict, domains: dict, must_be: dict, stats: dict) -> dict | None:
    """Chronological backtracking. Returns a full assignment, or None if there is none.

    assignment  the partial assignment so far (you may add to it and remove from it)
    domains     the colours to try for each region, e.g. {"A": ["Red", "Maroon"], ...}
    stats       a dict {"nodes": 0}; add 1 to stats["nodes"] for EVERY value you try,
                before you check it, whether it passes or not
    """
    # 1 (stop): every region has a colour -> return a COPY of the full assignment.
    if all(region in assignment for region in REGIONS):
        return dict(assignment)

    # 2 (pick): the first region in REGIONS that is not yet filled.
    region = next(r for r in REGIONS if r not in assignment)

    # 3 (try): each colour in the domain, in order.
    for colour in domains[region]:
        stats["nodes"] += 1                      # count BEFORE the check, always
        if consistent(region, colour, assignment, must_be):
            assignment[region] = colour          # commit the choice
            solution = backtrack(assignment, domains, must_be, stats)
            if solution is not None:             # deeper call found one -> pass it up
                return solution
            del assignment[region]               # 4: undo, and try the next colour
    # No colour worked: this branch is stuck, tell the caller to backtrack.
    return None


def filter_domains(must_be: dict) -> dict:
    """An improvement: apply rule R2 BEFORE the search starts.

    Return a dict of domains in which every region named in must_be keeps
    only colours equal to must_be[region]. Keep the order of COLOURS.
    Example: filter_domains({"D": "Red"}) gives
        {"A": ["Red", "Maroon"], "B": ["Red", "Maroon"],
         "C": ["Red", "Maroon"], "D": ["Red"]}
    A must_be colour that is not in COLOURS leaves that region with [].
    """
    # Keep only the pinned colour for must_be regions; others keep every colour.
    # A pinned colour outside COLOURS leaves an empty domain -> infeasible, found before search.
    return {region: [c for c in COLOURS if region not in must_be or c == must_be[region]]
            for region in REGIONS}


# ---------------------------------------------------------------------------
# Done for you. Read it, but you do not need to change it.
# ---------------------------------------------------------------------------

def solve(must_be: dict, prefilter: bool = False) -> ColourResult:
    """Solve the colouring once and report the result, like a planner's solve()."""
    if prefilter:
        domains = filter_domains(must_be)
        for region in REGIONS:
            if not domains[region]:                     # nothing left to try
                return ColourResult(False, {}, 0, f"R2: no allowed colour for {region}")
    else:
        domains = {region: list(COLOURS) for region in REGIONS}

    stats = {"nodes": 0}
    solution = backtrack({}, domains, must_be, stats)
    if solution is None:
        return ColourResult(False, {}, stats["nodes"],
                            "R1/R2: no colouring satisfies every rule")
    return ColourResult(True, solution, stats["nodes"])


def report(label: str, result: ColourResult) -> None:
    if result.feasible:
        colours = ", ".join(f"{r}={result.assignment[r]}" for r in REGIONS)
        print(f"{label:<32} solved   {colours}   nodes={result.nodes_expanded}")
    else:
        print(f"{label:<32} no plan  {result.reason}   nodes={result.nodes_expanded}")


if __name__ == "__main__":
    report("Lecture rule, baseline", solve(LECTURE_RULE))
    report("Lecture rule, with filter", solve(LECTURE_RULE, prefilter=True))
    report("A and D Red, baseline", solve({"A": "Red", "D": "Red"}))
    report("A and D Red, with filter", solve({"A": "Red", "D": "Red"}, prefilter=True))
    report("D Blue, with filter", solve({"D": "Blue"}, prefilter=True))
