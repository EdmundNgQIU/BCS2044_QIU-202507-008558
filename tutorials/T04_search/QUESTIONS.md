# T04 · Searching for a route, then climbing a hill

**Topic:** Lecture 4, Solving Problems by Searching (problem formulation, BFS, DFS) and Search in Complex Environments (local search by hill climbing, an environment that changes)
**Time:** about 60 minutes. **Work:** individual. You may discuss with your neighbour, but write your own answers.

**By the end you can**

1. Write a search problem in the five parts from the lecture.
2. Code BFS and DFS with one search loop, changing only how the frontier is used.
3. Code hill climbing and random restart, and explain why hill climbing can get stuck.
4. Explain what your reading-list agent needs from search, ready for next week's lecture.

---

## Why this tutorial matters for your assignment

Your **Autonomous Reading-List Planning Agent** has to search for a reading list by itself, and the bookstore it reads from changes every 12 hours. Today you practise the search skills on two small problems you can trace by hand: the Home to School map from Lecture 4 (Part A) and a foggy hiking trail (Part B). Next week's lecture and T05 show how to search for a reading list.

---

## Before you start (1 minute)

```powershell
.\.venv\Scripts\Activate.ps1
git switch main
git pull
python tools\get_tutorial.py T04_search
git switch -c t04
```

Write your answers in `ANSWERS.md` in this folder. Only the Python standard library is used today.

---

## What you need for Part B: local search in one minute

BFS and DFS keep a **frontier** of many paths, and the answer is a **path**. In some problems the path does not matter, only the place where you end up. Then you can use **local search**:

- Keep only **one current state**.
- Look at its **neighbours** (states one small change away).
- Move to the best neighbour if it is **better**. Stop when no neighbour is better.

Instead of a goal test, local search uses an **objective function**, a number that says how good a state is. Here it is the height of a post. Hill climbing uses almost no memory, but it can stop on a **local maximum**: a point higher than its neighbours but not the highest overall. **Random restart** runs hill climbing again from several starts and keeps the best result.

---

## Question 1 · Formulate before you search (8 minutes)

**a)** Open `route_search.py` and read the `RouteProblem` class. In the table in `ANSWERS.md`, write which method or line gives each of the five parts (initial state, actions, transition model, goal test, path cost), and what it gives for the state `"Shop"`.

**b)** Open `hill_climb.py` and read the docstring at the top. Formulate the foggy trail problem: what is a state, what are the actions from post 5, and what replaces the goal test? Why does the path cost not matter here?

## Question 2 · Code BFS and DFS (15 minutes)

Open `route_search.py`. Read the search loop in the docstring at the top, then complete `bfs()` by following its six `TODO` steps. Then complete `dfs()`. It is the same loop with two small changes, listed in its `TODO`.

Check your code:

```powershell
python tutorials\T04_search\check_route_search.py
```

The checker also runs your code on the tree from Lecture 4, Example question 2, and on a map where the goal cannot be reached. All checks must pass. Paste the output into **Question 2** of `ANSWERS.md`.

> Hint: in `bfs()` take a path with `frontier.popleft()`; in `dfs()` with `frontier.pop()`. Everything else is the same apart from `reversed(...)` when DFS adds children.
> You may ask Copilot Chat for a **hint**. Declare it in the AI use table.

## Question 3 · Run and compare (7 minutes)

```powershell
python tutorials\T04_search\route_search.py
```

Paste the output, fill in the comparison table in `ANSWERS.md`, then answer:

1. The shortest route is Home → Park → Library → School (7 km). Did BFS or DFS find it? Explain why not, using what each search pays attention to.
2. The lecture says BFS finds the fewest moves. Why does that not give the fewest kilometres on this map?
3. Suggest one change to how the frontier chooses the next path so that the search prefers fewer kilometres. One sentence is enough.

## Question 4 · Code hill climbing and random restart (15 minutes)

Open `hill_climb.py`. Complete the two functions marked `TODO`:

1. `hill_climb(heights, start)` moves to the highest neighbour until no neighbour is higher. Add 1 to `evaluations` for every neighbour height you look at.
2. `random_restart(heights, starts)` runs `hill_climb` from every start, keeps the highest peak and adds up all the evaluations.

Check your code, then run it:

```powershell
python tutorials\T04_search\check_hill_climb.py
python tutorials\T04_search\hill_climb.py
```

Paste both outputs into **Question 4** of `ANSWERS.md`.

> Hint: `max(posts, key=lambda p: heights[p])` gives the highest neighbour. Use `<=` in the stop test, so the climb also stops on flat ground.

## Question 5 · Explain it, then look ahead (12 minutes)

Answer in your own words in `ANSWERS.md`.

1. The climb from post 0 stops at post 2. Why does it stop there? What is post 2 called?
2. Random restart found post 12, the highest post. How many evaluations did that cost, compared with the single climb from post 0? Is random restart **guaranteed** to find the highest post? Explain with the starts it used.
3. Hill climbing never steps downhill. Describe one idea that would sometimes let it walk out of post 2 and reach a higher hill.
4. BFS keeps a whole frontier of paths. How many states does hill climbing keep at a time? Why does that matter when a problem has millions of states?
5. **A changing environment.** The bookstore feed your agent reads changes every 12 hours (prices go up and down, books go out of stock). Why can the agent not search once and keep that answer for the whole semester? What should every run of the agent do?
6. **Looking ahead to next week.** Your agent must pick one book for each of the five topics in `TOPICS` (see `src/model.py` in your assignment repository). Is the answer a path, like the route, or a final state, like the trail? Does the order in which the books are picked matter? List the five slots the agent must fill.

---

## Submit (by the end of class)

```powershell
python tools\check_submission.py
git add tutorials/T04_search
git commit -m "Answer T04 search"
git push -u origin t04
```

1. On GitHub, open a pull request from `t04` into `main` of **your own repository** and request **siewkienmah** as reviewer.
2. On eQIU, submit the **pull request link** and the **ZIP downloaded from GitHub** (t04 branch › Code › Download ZIP), renamed `[course code]-[student ID]-T04.zip`.
