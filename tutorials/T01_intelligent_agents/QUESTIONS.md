# T01 · Intelligent Agents

**Topic:** Week 1a slides 12 to 25 (agents and environments, PEAS, environment properties, agent structures)
**Time:** 15 minutes in class. **Work:** individual. You may discuss with your neighbour, but write your own answers.

**By the end you can**

1. Specify a task environment using PEAS.
2. Classify an environment by its properties.
3. Explain why a model-based agent can do better than a simple reflex agent, and code one.

---

## Before you start (1 minute)

```powershell
.\.venv\Scripts\Activate.ps1
git switch main
git pull
python tools\get_tutorial.py T01_intelligent_agents
git switch -c t01
```

Write your answers in `ANSWERS.md` in this folder.

---

## Question 1 · PEAS (4 minutes)

A university installs a **smart irrigation controller** for its campus gardens. It decides when to switch the water valves on and off for each garden zone, using soil moisture sensors and the weather forecast. The goal is healthy plants while using as little water as possible.

Complete the PEAS table in `ANSWERS.md`. Give at least **two** items in each row.

> Hint: slide 17. The performance measure describes what we want to achieve in the environment, not what the agent does.

## Question 2 · Environment properties (4 minutes)

For the same smart irrigation controller, choose one option for each property in `ANSWERS.md` and give a **short reason** (one line).

> Hint: slides 18 and 19. There can be more than one defensible answer. The reason is what counts.

## Question 3 · From reflex to model-based (6 minutes)

The simple reflex vacuum agent from T00 moves back and forth forever, even when both squares are clean. That wastes battery.

Open `model_based_agent.py`. Complete the `act` method so the agent **remembers** the status of each square:

- If the current square is `"Dirty"`, return `"Suck"`.
- If **both** squares are known to be clean, return `"NoOp"` (stop).
- Otherwise, move to the other square (`"Right"` from A, `"Left"` from B).

Check your code:

```powershell
python tutorials\T01_intelligent_agents\check_model_based_agent.py
```

Then answer the short question about it in `ANSWERS.md`.

> Hint: slide 22. The internal state is updated from each percept before the agent chooses an action.
> You may ask Copilot Chat for a **hint**. Declare it in the AI use table.

---

## Submit (by the end of class)

```powershell
git add .
git commit -m "Answer T01 intelligent agents"
git push -u origin t01
```

1. On GitHub, open a pull request from `t01` into `main` of **your own repository** and request **siewkienmah** as reviewer.
2. On eQIU, submit the **pull request link** and the **ZIP downloaded from GitHub** (t01 branch › Code › Download ZIP), renamed `[course code]-[student ID]-T01.zip`.
