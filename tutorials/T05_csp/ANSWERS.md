# T05 · Answers

**Name:** Edmund Ng Wen Xuan
**Student ID:** QIU-202507-008558
**Course code:** BCS 2143

## Question 1 · Formulate the reading list as a CSP

1. Variables, and how many:

   There are a total of 5 variables, one per topic in the TOPICS order, which is V1 to V5, each taking a Book as its value.

2. Domain of one variable, before any constraint is applied:

   All books in the catalogue whose topic matches the variable, before any constraint, which includes out-of-stock and low-rated books.

3. C1 to C6 sorted into groups:

   | Unary (one book alone) | Binary (a pair of books) | Global (the whole list) |
   |---|---|---|
   | C2, C3 | C5 | C4, C6 |

   (C1 is baked into the formulation: one variable per topic.)

4. The objective, and why the first valid list may not be the answer:

   Maximising the total rating and minimising the total price. Backtracking returns the first valid assignment, but a later branch may or may not hold a higher rated combination. So what this means is the first valid list isn't always the best one.

## Question 2 · Check results

```text
PASS  consistent allows any colour on an empty map
PASS  consistent rejects a colour already used by a neighbour (R1)
PASS  consistent ignores regions that do not touch (A and C)
PASS  consistent rejects a colour the must_be rule forbids (R2)
PASS  consistent does not change the assignment
PASS  filter_domains keeps only Red for D and both colours elsewhere
PASS  filter_domains leaves [] for a colour that does not exist
PASS  lecture rule, baseline: finds a valid colouring
PASS    ...and counts 12 nodes
PASS  lecture rule, with filter: finds a valid colouring
PASS    ...and counts 11 nodes
PASS  B must be Maroon, baseline: finds a valid colouring
PASS    ...and counts 6 nodes
PASS  A and D Red, baseline (no solution): reports no solution
PASS    ...and counts 8 nodes
PASS  A and D Red, with filter (no solution): reports no solution
PASS    ...and counts 6 nodes
PASS  baseline returns the lecture answer A=Maroon B=Red C=Maroon D=Red

18 of 18 checks passed.
```

```text
Lecture rule, baseline           solved   A=Maroon, B=Red, C=Maroon, D=Red   nodes=12
Lecture rule, with filter        solved   A=Maroon, B=Red, C=Maroon, D=Red   nodes=11
A and D Red, baseline            no plan  R1/R2: no colouring satisfies every rule   nodes=8
A and D Red, with filter         no plan  R1/R2: no colouring satisfies every rule   nodes=6
D Blue, with filter              no plan  R2: no allowed colour for D   nodes=0
```

## Question 3 · Explain it, then connect it to your assignment

1. The 12 tries of the baseline, in order, each marked OK or broken, with the backtrack marked:

   | Node | Try | OK or broken (R1 or R2) |
   |---|---|---|
   | 1 | A=Red | OK |
   | 2 | B=Red | broken (R1: same colour as A, which B touches) |
   | 3 | B=Maroon | OK |
   | 4 | C=Red | OK |
   | 5 | D=Red | broken (R1: same colour as A, which D touches) |
   | 6 | D=Maroon | broken (R2: D must be Red) |
   | 7 | C=Maroon | broken (R1: same colour as B, which C touches) |
   | 8 | A=Maroon  ← backtrack: C's colours all failed, undo B, undo A | OK |
   | 9 | B=Red | OK |
   | 10 | C=Red | broken (R1: same colour as B, which C touches) |
   | 11 | C=Maroon | OK |
   | 12 | D=Red | OK — full solution found |

2. The try that disappeared with `filter_domains`, why, and which of C1 to C6 you could apply the same way:

   With `filter_domains({"D": "Red"})` the domain of D shrinks to `["Red"]`. The
   disappeared trial is **node 6, D=Maroon**, which was broken by R2 in the baseline.
   That try never happens: because D can only ever be Red, the search never wastes a
   trial on D=Maroon — 12 nodes become 11. (Verified by running the filtered search.)

   In the assignment, the same idea applies to the **unary** constraints: **C2** (in
   stock) and **C3** (rating ≥ 3) can be applied before the search — exactly what
   `_domains()` in planner.py does, keeping only books that are in stock and rated ≥ 3.
   C5, C4 and C6 cannot be pre-filtered this way: they involve pairs or the whole list.

3. Where your `backtrack()` counts a node, and why it counts before the check:

   `stats["nodes"] += 1` runs at the top of the colour loop in `backtrack()`, before
   `consistent()` is called. Counting before the check means every value tried counts —
   a value that fails R1 or R2 still cost work: the search picked a region, took a value
   out of the domain, and tested it. Counting only passing values would under-report the
   search cost and make two solvers look equal when one prunes better. It also matches
   the assignment's rule "count every value you try to assign" in `Plan.nodes_expanded`.

4. What must change to return the best list instead of the first one:

   Do not stop at the first solution. Keep searching all branches, remember the best
   complete assignment found so far (compare total rating, then total price), and return
   it after the whole tree has been explored. Optionally prune: skip a branch early when
   it cannot beat the best plan found so far (a bound), which keeps the search exact but
   faster. This is what `_baseline` in planner.py does — it explores every branch and
   keeps `best`, instead of returning at the first leaf.

5. One infeasible case you can detect before searching, and why others are only found after the search:

   Before searching: a **unary** failure — e.g. `{"D": "Blue"}`, where D has no allowed
   colour at all (the domain becomes empty), or in the assignment, a topic with no book
   in stock (C2) or none rated ≥ 3 (C3). These need no search: the domain is empty
   before the first choice.

   After searching: failures caused by combinations — e.g. `{"A": "Red", "D": "Red"}`:
   A and D touch, so they cannot share a colour, but every region still has at least one
   colour available. No single-region check reveals the conflict; only trying all
   assignments and exhausting them proves infeasibility.

---

## AI use declaration

Tick one and describe briefly. Be honest: using AI is allowed, hiding it is not.

- [ ] I did not use any AI tool for this tutorial.
- [x] I used GitHub Copilot or another AI tool, as described below.

| Question | Tool | What I asked or accepted | What I changed or checked myself |
|---|---|---|---|
| Q2 | Qwen 4 35B A3B (chat assistant) | Implementing the three TODO functions in colouring.py (consistent, backtrack, filter_domains) | Ran check_colouring.py myself; all 18 checks pass and the node counts match the expected values |
| Q3.1, Q3.2 | Qwen 4 35B A3B (chat assistant) | Generated the 12-node execution trace and identified the disappeared trial | Verified both traces by instrumented runs; confirmed 12 vs 11 nodes myself |
| Q3.3–3.5 | Qwen 4 35B A3B (chat assistant) | Drafted explanations linking backtracking to the assignment planner | Reviewed each answer against planner.py and my own understanding |
