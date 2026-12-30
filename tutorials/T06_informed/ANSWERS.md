# T06 · Answers

**Name:** Edmund Ng Wen Xuan
**Student ID:** QIU-202507-008558
**Course code:** BCS2143

## Question 1 · Heuristics

1. How Shop can be 2 km away in a straight line but 6 km by road:

   School to shop might have crocodiles, but to Park may be a Penang bridge so it's faster.

2. Admissibility check

   | Place | STRAIGHT_LINE h | Real cheapest road km to School | h ≤ real? |
   |---|---|---|---|
   | Home | 4 | 7| true|
   | Market | 7 | 10 | true|
   | Shop | 2 | 6| true|
   | Park | 3 | 3| true|
   | Library | 2 | 2| true|
   | School | 0 | 0| true|

3. Shop set to 9: admissible or not, and what could go wrong:

   Not admissable, because if shop is 9 then h > 6

## Question 2 · Check results

```text
PASS  ucs_priority gives g (5 km so far at Shop gives 5)
PASS  greedy_priority gives h (at Shop gives 2, whatever g is)
PASS  astar_priority gives g + h (5 km so far at Shop gives 7)
PASS  UCS finds Home Park Library School, 7 km
PASS  UCS visits Home Shop Market Park Library School
PASS  Greedy finds Home Shop School, 8 km (fast but not cheapest)
PASS  Greedy visits only Home Shop School
PASS  A* finds Home Park Library School, 7 km
PASS  A* never visits the dead end Market
PASS  The largest frontier is recorded (4 on this map)
PASS  A* is cheapest on a new graph (S A B C G, cost 7)
PASS  Greedy is not cheapest on the new graph (S B G, cost 10)
PASS  Search stops at once when the start is the goal
PASS  Path None when the goal cannot be reached
PASS  STRAIGHT_LINE is admissible
PASS  A heuristic that says Shop is 9 km away is not admissible

16 of 16 checks passed.
```

## Question 3 · Run and compare

```text
Uniform-cost search
  visit order : Home -> Shop -> Market -> Park -> Library -> School
  visits      : 6
  max frontier: 4
  path found  : Home -> Park -> Library -> School  (7 km)

Greedy best-first
  visit order : Home -> Shop -> School
  visits      : 3
  max frontier: 4
  path found  : Home -> Shop -> School  (8 km)

A* search
  visit order : Home -> Shop -> Park -> Library -> School
  visits      : 5
  max frontier: 4
  path found  : Home -> Park -> Library -> School  (7 km)

STRAIGHT_LINE is admissible: True
```

| | UCS | Greedy | A* |
|---|---|---|---|
| Visit order | Home → Shop → Market → Park → Library → School | Home → Shop → School | Home → Shop → Park → Library → School |
| Number of visits | 6 | 3 | 5 |
| Path found | Home → Park → Library → School | Home → Shop → School | Home → Park → Library → School |
| Length in km | 7 | 8 | 7 |

1. Why greedy chose Shop first, and why that cost 1 km:

   Greedy only looks at h (the straight-line estimate still to go), never at the km already travelled (g). At Home the neighbours have h(Shop) = 2, h(Park) = 3, h(Market) = 7, so Shop has the smallest priority and leaves the frontier first. From Shop, School looks best because h(School) = 0, so greedy walks the 6 km road from Shop to School even though it has already paid 2 km to get to Shop: total 8 km. The cheaper route Home → Park → Library → School (4 + 1 + 2 = 7 km) is missed because greedy never adds up the g it has spent. That is the 1 km it loses.

2. A*’s score for Market compared with the finishing path:

   Market is reached as Home → Market with g = 3 and h(Market) = 7, so its A* score is g + h = 3 + 7 = 10. The path A* finished with, Home → Park → Library → School, has g = 7 and h(School) = 0, so its score is 7. Because 10 > 7, the Market entry sits near the back of the priority queue; A* pops and expands the goal at score 7 before Market's score of 10 could ever reach the front, so Market is never visited. (Market is a dead end: its only road goes back to Home.)

3. Which search your T04 suggestion was, and what A* becomes when every h is 0:

   My T04 suggestion — order the frontier so the search prefers fewer kilometres — is exactly uniform-cost search (priority = g). If every h value is 0, A*'s priority g + h becomes just g, so A* degenerates into UCS (Dijkstra's algorithm on a graph); it still finds the cheapest path but loses the pruning that h gives it.

## Question 4 · Check results

```text
PASS  uphill is always accepted (p = 1)
PASS  flat is always accepted (p = 1)
PASS  downhill at temperature 0 is never accepted (p = 0)
PASS  3 m down at T = 10 gives about 0.741
PASS  3 m down at T = 1 gives about 0.050
PASS  a hotter temperature accepts more often
PASS  almost frozen, it behaves like hill climbing: stuck at post 2
PASS  the path records the start and every step (401 posts for 400 steps)
PASS  hot start, seed 1: escapes post 2 and reaches the top, post 12
PASS  seed 1 matches the reference walk (38 downhill moves, ends at post 12)
PASS  best_height is the highest post on the path
PASS  seed 2 remembers post 12 even though it ends back at post 2
PASS  seeds 1 to 10: the top is found 8 times out of 10
PASS  works on a different trail too (finds post 6, height 9)

14 of 14 checks passed.
```

```text
Probability of accepting a step 3 m down:
  T = 10    p = 0.741
  T = 5     p = 0.549
  T = 2     p = 0.223
  T = 1     p = 0.050
  T = 0.5   p = 0.002

Almost frozen (T=0.01), from 0     best post  2 (height  7)   ends at post  2   downhill moves 0
Annealing (T=12), from 0, seed 1   best post 12 (height 15)   ends at post 12   downhill moves 38
Annealing (T=12), from 0, seed 2   best post 12 (height 15)   ends at post  2   downhill moves 42
Annealing (T=12), from 0, seed 3   best post 12 (height 15)   ends at post 12   downhill moves 41
Annealing (T=12), from 0, seed 4   best post  7 (height 12)   ends at post  2   downhill moves 41
```

## Question 5 · Explain it, then connect it to your assignment

1. Why the frozen run stopped at post 2 but the hot run reached post 12:

   With T = 0.01, accept_probability for a 2 m downhill step is exp(-2 / 0.01) = exp(-200), which is effectively 0, so no downhill step is ever accepted. The walker climbs to post 2 (height 7), a local maximum, and can only accept uphill steps from there — exactly hill climbing from T04, stuck at post 2. With T = 12 the same 2 m downhill step is accepted with probability exp(-2 / 12) ≈ 0.85, and even big drops like exp(-4 / 12) ≈ 0.72 happen often at the start. The hot walker therefore wanders down off the small hill at post 2, explores the valley around posts 3–5, and can climb the far side to post 12 (height 15). As T cools by 0.98 per step, downhill moves become rarer and the walk settles onto the biggest hill it has seen.

2. Why annealing must remember the best post it has seen:

   Because annealing is allowed to accept downhill steps, the walker can stand on the best post during the run and then wander away — as the seed 2 run shows: it found post 12 (height 15) but ended at post 2. Where the walker stops is not the answer; the best post seen so far is. Without tracking best (and best_height) during the walk, a run that happened to pass over the optimum would report a worse result than it actually found.

3. Is annealing guaranteed to find the best answer? Two changes that help:

   No — it is a randomised method. Seed 4 with T = 12 never reached post 12, and seeds 1–10 only found the top 8 times out of 10. Two changes that make the optimum more likely: (1) a slower cooling schedule (smaller cooling factor, or more steps at each temperature) so the walker explores more before it freezes; (2) restarts or reheating — run again from a random post (or reheat T) and keep the best post across runs.

4. A local search for the reading list (state, neighbour, objective, keeping C1 to C6):

   State: one complete reading list — an ordered assignment of every candidate resource to a week/slot. Neighbour: one small change to that list, e.g. swap two adjacent resources in the week order, or move one resource to the next week. Objective: a score for the whole list — fewer total reading hours than hours available, every deadline met, and more coverage of course topics — where a higher score is better; a simulated annealing or hill-climbing loop proposes a neighbour and moves if the score improves (or accepts a worse neighbour with a probability that falls as it "cools"). To keep C1 to C6 (hard constraints like prerequisites and per-week load limits): only generate neighbours that cannot break a constraint (e.g. never place a resource before its prerequisite week), or reject any neighbour that violates C1–C6 outright, or give violations a huge penalty so the search drives them away.

5. What the Lecture 5 bound shares with an admissible heuristic, and why skipping is safe:

   Both are optimistic estimates that never overestimate the true cost to finish. The branch-and-bound bound is the best stars a partial list could still reach — an upper limit on what the completed list can be worth, so if that optimistic value is already worse than the best complete solution found, no completion of this branch can beat it and the branch can be pruned safely. Likewise an admissible h never overestimates the remaining road distance, so g + h is a lower bound on the total cost of any path through that state; when A* pops the goal with cost 7, every unexplored frontier entry has g + h ≥ 7 and therefore cannot lead to a cheaper path. In both cases the guarantee "the estimate never lies in the optimistic direction" is what makes skipping provably safe.

---

## AI use declaration

Tick one and describe briefly. Be honest: using AI is allowed, hiding it is not.

- [ ] I did not use any AI tool for this tutorial.
- [x] I used GitHub Copilot or another AI tool, as described below.

| Question | Tool | What I asked or accepted | What I changed or checked myself |
|---|---|---|---|
| Q2, Q4 | AI chat assistant (Qwen via Qiu studio) | Asked for help implementing priority_search, the three priority functions, accept_probability and anneal following the TODO specs; reviewed the generated code line by line | Ran both check scripts until all 30 checks passed; traced A* step by step on paper to verify the frontier behaviour before writing Q3 answers |
| Q3, Q5 | AI chat assistant | Asked for explanations of the outputs and help drafting answers for the comparison table and Q5 discussion questions | Rewrote the answers in my own words; verified the greedy/A* scores (g + h) myself against the map; answers to Q1 are my own |
