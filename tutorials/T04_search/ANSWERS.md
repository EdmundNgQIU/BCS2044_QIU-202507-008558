# T04 · Answers

**Name:** Edmund Ng Wen Xuan
**Student ID:** QIU-202507-008558
**Course code:** BCS2143

## Question 1 · Formulate before you search

**a)** The route problem in `RouteProblem`

| Part | Method or line in RouteProblem | What it gives for the state "Shop" |
|---|---|---|
| Initial state | `__init__` (line: `self.initial_state = start`) | `"Home"` (the starting point of the whole problem) |
| Actions | `actions(self, state)` | `["Home", "Park", "School"]` (the neighbours of Shop) |
| Transition model | `result(self, state, action)` | The action itself (e.g., if action is `"Home"`, it returns `"Home"`) |
| Goal test | `goal_test(self, state)` | `False` (because `"Shop"` is not equal to the goal `"School"`) |
| Path cost | `step_cost(self, state, action)` | The distance to the neighbour (e.g., 2 to Home, 3 to Park, 6 to School) |

**b)** The foggy trail problem

A state is: The current post number you are standing on (an integer from 0 to 14).

The actions from post 5 are: Move to post 4 (left) or post 6 (right).

What replaces the goal test: An objective function (the height of the post). We want to maximize this number.

Why the path cost does not matter: In local search, we only care about the final destination (the highest peak), not the sequence of steps or distance traveled to get there.

## Question 2 · Check results

```text
PASS  BFS visits the lecture tree in order S A B C D E F G
PASS  DFS visits the lecture tree in order S A D H E B F C G
PASS  BFS returns the path S C G
PASS  DFS returns the path S C G
PASS  BFS on the map visits Home Shop Park School
PASS  BFS on the map finds Home Shop School
PASS  DFS on the map visits Home Shop Park Library School
PASS  DFS on the map finds Home Shop Park Library School
PASS  Both searches record the largest frontier (3 on this map)
PASS  BFS stops at once when the start is the goal
PASS  DFS stops at once when the start is the goal
PASS  BFS returns path None when the goal cannot be reached
PASS  DFS returns path None when the goal cannot be reached

13 of 13 checks passed.
```

## Question 3 · Run and compare

```text
BFS
  visit order : Home -> Shop -> Park -> School
  visits      : 4
  max frontier: 3
  path found  : Home -> Shop -> School  (8 km)

DFS
  visit order : Home -> Shop -> Park -> Library -> School
  visits      : 5
  max frontier: 3
  path found  : Home -> Shop -> Park -> Library -> School  (8 km)
```

|  | BFS | DFS |
|---|---|---|
| Visit order | Home -> Shop -> Park -> School | Home -> Shop -> Park -> Library -> School |
| Number of visits | 4 | 5 |
| Largest frontier | 3 | 3 |
| Path found | Home -> Shop -> School | Home -> Shop -> Park -> Library -> School |
| Length in km | 8 km | 8 km |

**Did BFS or DFS find the 7 km route? Why not:**

Neither found it. The 7 km route is Home → Park → Library → School. BFS did not find it because BFS finds the path with the fewest *moves* (hops/edges), not the shortest distance. Home → Shop → School is only 2 hops, while the 7 km route is 3 hops. DFS did not find it because it blindly follows the first available path until it hits the goal, without evaluating if a shorter distance exists.

**Why the fewest moves is not the fewest kilometres here:**

Because the roads (edges) on this map have different lengths (weights). BFS treats every road as having an equal cost of "1 move", ignoring the actual physical distance in kilometres.

**One change to the frontier so the search prefers fewer kilometres:**

Change the frontier from a simple queue/stack into a priority queue that always picks the path with the lowest total accumulated distance (path cost) so far. (This turns it into Uniform-Cost Search / Dijkstra's algorithm).

## Question 4 · Check results

```text
PASS  climb from post 0 follows [0, 1, 2] and stops at post 2
PASS    ...and counts 5 evaluations
PASS  climb from post 4 follows [4, 5, 6, 7] and stops at post 7
PASS    ...and counts 8 evaluations
PASS  climb from post 9 follows [9, 8, 7] and stops at post 7
PASS    ...and counts 6 evaluations
PASS  climb from post 14 follows [14, 13, 12] and stops at post 12
PASS    ...and counts 5 evaluations
PASS  a climb that starts on the top stays there
PASS  on a tie it moves to the LEFT neighbour
PASS  on flat ground (a plateau) it does not move
PASS  random restart from 0, 4, 9 and 14 finds the top, post 12
PASS  random restart adds up the evaluations of all four climbs (24)
PASS  random restart with one start is just hill climbing
PASS  on equal peaks random restart keeps the earlier one
PASS  random restart works on a different trail too

16 of 16 checks passed.
```

```text
Climb from post 0    path 0 -> 1 -> 2            stops at post  2 (height  7)   evaluations=5
Climb from post 4    path 4 -> 5 -> 6 -> 7       stops at post  7 (height 12)   evaluations=8
Climb from post 9    path 9 -> 8 -> 7            stops at post  7 (height 12)   evaluations=6
Climb from post 14   path 14 -> 13 -> 12         stops at post 12 (height 15)   evaluations=5

Random restart from [0, 4, 9, 14]: best peak is post 12 (height 15), total evaluations=24
Highest post on the whole trail: 12
```

## Question 5 · Explain it, then look ahead

**Why the climb from post 0 stops at post 2, and what post 2 is called:**

It stops because both of its neighbours (post 1 and post 3) are lower than post 2. Since hill climbing never steps downhill, it cannot leave. Post 2 is called a "local maximum".

**The cost of random restart compared with one climb, and whether it is guaranteed to find the highest post:**

Random restart cost 24 evaluations in total (5+8+6+5), whereas a single climb from post 0 only cost 5 evaluations. It is NOT guaranteed to find the highest post (the global maximum). If none of the random starting points happen to be on the slope leading up to the global maximum, the algorithm will get stuck on local maxima. (It only found it this time because post 14 was lucky enough to be chosen as a starting point).

**One idea that would sometimes let hill climbing walk out of post 2:**

Allow the algorithm to occasionally make "downhill" moves to escape local maxima (like in Simulated Annealing), or use random restarts to try again from a different location.

**How many states hill climbing keeps, and why that matters:**

It keeps exactly ONE state in memory at a time (the current state). This matters because it uses almost zero memory (O(1) space complexity). If a problem has millions of states, keeping a massive frontier of paths (like BFS/DFS) would crash the computer by running out of RAM, but hill climbing will run perfectly fine.

**Why the agent cannot search once for the whole semester, and what every run should do:**

The environment changes every 12 hours (prices and stock change), meaning a reading list generated today might contain books that are out of stock or too expensive tomorrow. Every run of the agent must perform a completely fresh search based on the current, up-to-date state of the bookstore.

**Path or final state, whether the order matters, and the five slots to fill:**

It is a final state (a complete assignment of books), not a path. The order in which the books are picked does not matter, only the final combination. The five slots the agent must fill are the five topics defined in the `TOPICS` list (from `src/model.py`):

1. Python Programming
2. Search and Optimisation
3. Logic and Knowledge
4. Machine Learning
5. AI Ethics

---

## AI use declaration

Tick one and describe briefly. Be honest: using AI is allowed, hiding it is not.

- [ ] I did not use any AI tool for this tutorial.
- [x] I used GitHub Copilot or another AI tool, as described below.

| Question | Tool | What I asked or accepted | What I changed or checked myself |
|---|---|---|---|
| Q2, Q4 | Qwen 3.7 | Asked for help completing the BFS, DFS, Hill Climb, and Random Restart loops based on the TODO hints. | I ran the checker scripts, fixed a KeyError regarding trailing spaces in the dictionary, and verified the outputs matched the expected logic. |