# T06 · Searching smarter: A*, then annealing

**Topic:** Lecture 6, Heuristic (Informed) Search and Local Search (heuristics, admissibility, uniform-cost, greedy best-first and A* search, simulated annealing)
**Time:** about 60 minutes. **Work:** individual. You may discuss with your neighbour, but write your own answers.

**By the end you can**

1. Explain what a heuristic is and check that it is admissible.
2. Code uniform-cost, greedy best-first and A* search with one loop and a priority queue.
3. Code simulated annealing and explain why it can escape a local maximum.
4. Explain how heuristics, bounds and local search can help your reading-list planner.

---

## Why this tutorial matters for your assignment

In T04 you wrote BFS and DFS, and found that neither looks at kilometres. Today the same loop chooses the next path by a **score**, so it finds the cheapest route while exploring less. Part B returns to the foggy trail and fixes hill climbing’s weakness. Both ideas carry over to your **Autonomous Reading-List Planning Agent**: an optimistic estimate lets a search skip hopeless options, and a local search can improve a complete list one swap at a time.

---

## Before you start (1 minute)

```powershell
.\.venv\Scripts\Activate.ps1
git switch main
git pull
python tools\get_tutorial.py T06_informed
git switch -c t06
```

Write your answers in `ANSWERS.md` in this folder. Only the Python standard library is used today.

---

## Question 1 · Heuristics (8 minutes)

Open `informed_search.py` and read the docstring and `STRAIGHT_LINE`.

1. Shop is only **2 km** from School in a straight line, but **6 km** by road. Explain in one sentence how that can be true.
2. A heuristic is **admissible** if it never overestimates the real cheapest cost to the goal. In the table in `ANSWERS.md`, write the real cheapest road distance from each place to School, then show that every `STRAIGHT_LINE` value is less than or equal to it.
3. Suppose someone sets Shop’s value to 9. Is it still admissible? What could go wrong if A* used it?

## Question 2 · Code UCS, greedy and A* (15 minutes)

Open `informed_search.py` and complete, in this order:

1. The three one-line functions `ucs_priority`, `greedy_priority` and `astar_priority`. Each returns a function of `(g, state)`.
2. `priority_search(problem, priority)`. It is the T04 loop, but the frontier is a priority queue (`heapq`). Follow its six `TODO` steps.

Check your code:

```powershell
python tutorials\T06_informed\check_informed_search.py
```

Paste the output into **Question 2** of `ANSWERS.md`.

> Hint: `heapq.heappop(frontier)` always takes the smallest tuple, and the tuple starts with the priority. That one line is what makes the search “informed”.
> You may ask Copilot Chat for a **hint**. Declare it in the AI use table.

## Question 3 · Run and compare (8 minutes)

```powershell
python tutorials\T06_informed\informed_search.py
```

Paste the output, fill in the comparison table in `ANSWERS.md`, then answer:

1. Greedy went Home → Shop → School. Use the h values to explain why it chose Shop first, and why that cost it 1 km.
2. UCS visited Market but A* did not. Work out A*’s score g + h for Market and compare it with the score of the path A* finished with.
3. In T04 Question 3 you suggested a change so the search prefers fewer kilometres. Which of today’s three searches is that change? What does A* become if every h value is 0?

## Question 4 · Code simulated annealing (15 minutes)

Open `annealing.py`. Complete:

1. `accept_probability(delta, temperature)` with the three cases in its docstring.
2. `anneal(...)` by following its six `TODO` steps. Use the random number generator **exactly** as the docstring says, so everyone gets the same walk.

Check your code, then run it:

```powershell
python tutorials\T06_informed\check_annealing.py
python tutorials\T06_informed\annealing.py
```

Paste both outputs into **Question 4** of `ANSWERS.md`.

> Hint: only call `rng.random()` for a downhill step. An extra call shifts every later random number, and the reference-walk check will fail.

## Question 5 · Explain it, then connect it to your assignment (12 minutes)

Answer in your own words in `ANSWERS.md`.

1. The almost-frozen run (T = 0.01) stopped at post 2, like hill climbing in T04. The hot run (T = 12, seed 1) reached post 12. Use `accept_probability` to explain the difference.
2. Seed 2 found post 12 but **ended** at post 2. Why must annealing remember the best post it has seen, not just where it stops?
3. Seed 4 never reached post 12. Is simulated annealing guaranteed to find the best answer? Name two changes that would make it more likely.
4. **Local search for your planner.** Describe, in words only, a local search for the reading list: what is one state, what is a neighbour (one small change), and what objective decides whether a neighbour is better? How would you stop it from returning a list that breaks C1 to C6?
5. **Heuristics and bounds.** In Lecture 5, branch and bound used an optimistic bound: the best stars a partial list could still reach. What does that bound have in common with an admissible heuristic, and why does that make skipping safe?

---

## Submit (by the end of class)

```powershell
python tools\check_submission.py
git add tutorials/T06_informed
git commit -m "Answer T06 informed search"
git push -u origin t06
```

1. On GitHub, open a pull request from `t06` into `main` of **your own repository** and request **siewkienmah** as reviewer.
2. On eQIU, submit the **pull request link** and the **ZIP downloaded from GitHub** (t06 branch › Code › Download ZIP), renamed `[course code]-[student ID]-T06.zip`.
