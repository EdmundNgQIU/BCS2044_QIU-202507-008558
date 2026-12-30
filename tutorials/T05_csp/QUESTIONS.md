# T05 · Constraint satisfaction: backtracking, the baseline solver

**Topic:** Lecture 5, Constraint Satisfaction Problems (variables, domains and constraints, backtracking as DFS over partial assignments, filtering domains before search)
**Time:** about 60 minutes. **Work:** individual. You may discuss with your neighbour, but write your own answers.

**By the end you can**

1. Write a problem as variables, domains and constraints.
2. Code chronological backtracking and count every value it tries.
3. Shrink domains before the search starts, and report why a problem has no solution.
4. Explain what your assignment planner, `solve(books, budget, method)`, needs beyond today's code.

---

## Why this tutorial matters for your assignment

Your **Autonomous Reading-List Planning Agent** must choose one book per topic under six constraints (C1 to C6). The `"baseline"` method in `planner.py` is chronological backtracking, the method you code today, and it must count every value it tries in `nodes_expanded`. Today you practise on the four-region colouring, which is small enough to trace by hand. You do **not** write the assignment planner here. Question 3 asks you to plan, in words, how to carry the ideas over.

---

## Before you start (1 minute)

```powershell
.\.venv\Scripts\Activate.ps1
git switch main
git pull
python tools\get_tutorial.py T05_csp
git switch -c t05
```

Write your answers in `ANSWERS.md` in this folder. Only the Python standard library is used today.

---

## Question 1 · Formulate the reading list as a CSP (10 minutes)

Open `src/model.py` in your **assignment** repository and read `TOPICS` and the constants. Formulate the reading-list problem as a constraint satisfaction problem, in words only:

1. What are the **variables**? How many are there?
2. What is the **domain** of one variable, before any constraint is applied?
3. Sort C1 to C6 into three groups: constraints about **one book alone** (unary), about **a pair of books** (binary), and about **the whole list** (global).
4. What is the **objective**, and why does it mean the first valid list found may not be the answer?

> Hint: a unary constraint can be checked on a book by itself, without looking at any other chosen book.

## Question 2 · Code backtracking, the baseline solver (20 minutes)

Open `colouring.py`. It is the four-region map from Lecture 4 (backtracking), now written as a CSP in the Lecture 5 way. Complete the three functions marked `TODO`, in this order:

1. `consistent(region, colour, assignment, must_be)` checks rules R1 and R2 against the regions already filled.
2. `backtrack(assignment, domains, must_be, stats)` is chronological backtracking: **pick** the next empty region, **try** each colour, **check** it, go **deeper**, and **undo** when stuck. Add 1 to `stats["nodes"]` for **every** colour you try, before you check it.
3. `filter_domains(must_be)` applies rule R2 **before** the search starts. Lecture 5 calls this node consistency, or filtering the domains first.

Check your code, then run it:

```powershell
python tutorials\T05_csp\check_colouring.py
python tutorials\T05_csp\colouring.py
```

Paste both outputs into **Question 2** of `ANSWERS.md`.

> Hint: `backtrack` calls itself. The undo step is `del assignment[region]`, placed after the recursive call returns `None`.
> You may ask Copilot Chat for a **hint**. Declare it in the AI use table.

## Question 3 · Explain it, then connect it to your assignment (20 minutes)

Answer in your own words in `ANSWERS.md`.

1. Write the 12 colours the baseline tries for the lecture rule, in order, marking each **OK** or **broken (R1 or R2)**. Mark where the backtrack to A happens. Your list must end at 12 nodes, as your program printed.
2. With `filter_domains`, the same problem needs 11 nodes. Which try disappeared, and why? Which of C1 to C6 in your assignment could you apply the same way, before the search starts?
3. Your assignment says *count every value you try to assign* in `Plan.nodes_expanded`. Where in your `backtrack()` does that happen? Why count **before** the check and not only the values that pass?
4. `backtrack()` stops at the **first** solution. The reading-list planner must return the list with the **highest total rating, then the lowest total price**. Describe in words (no code) what must change in the search to return the best list instead of the first one.
5. For `{"A": "Red", "D": "Red"}` there is no colouring. Your planner must return `Plan(feasible=False, reason="C?: ...")`. Give one example of an infeasible case you can detect **before** searching (like `"R2: no allowed colour for D"` today), and say why other infeasible cases can only be found **after** the search has tried everything.

---

## Submit (by the end of class)

```powershell
python tools\check_submission.py
git add tutorials/T05_csp
git commit -m "Answer T05 CSP"
git push -u origin t05
```

1. On GitHub, open a pull request from `t05` into `main` of **your own repository** and request **siewkienmah** as reviewer.
2. On eQIU, submit the **pull request link** and the **ZIP downloaded from GitHub** (t05 branch › Code › Download ZIP), renamed `[course code]-[student ID]-T05.zip`.
