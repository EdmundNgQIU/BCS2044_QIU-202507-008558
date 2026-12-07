# T01 · Answers

**Name: Edmund Ng Wen Xuan**
**Student ID: QIU202507-008558**
**Course code: BCS2044**

## Question 1 · PEAS for the smart irrigation controller

| PEAS | Your answer (at least two items each) |
|---|---|
| **P**erformance measure | Plant growing time, harvest amount |
| **E**nvironment | Farm, Garden |
| **A**ctuators | Water pump, arduino |
| **S**ensors | Sensors, weather data |

## Question 2 · Environment properties

| Property | Your choice | Reason (one line) |
|---|---|---|
| Fully or partially observable | Partially | Soil mooisture is sampled at points, not everywhere |
| Single or multi-agent | Single | One controller acting alone |
| Deterministic or stochastic | Stochsatic | Weather and evaporation are unpredictble|
| Episodic or sequential | Sequential | Today's watering affects tomorow's soil |
| Static or dynamic |  dynamic | weather and soil change |
| Discrete or continuous | continuous | moisture, temperature |

## Question 3 · Model-based agent

Paste the output of `check_model_based_agent.py`:

PASS  Dirty square is cleaned
PASS  Moves on while B is unknown
PASS  Cleans A, moves, finds B clean, stops
PASS  Starts in B, cleans both, stops

4 of 4 checks passed.

In one or two sentences: what does the internal state let this agent do that the simple reflex agent in T00 cannot?

The conditions help the agent check if any part is dirty. If both is clean, it stops.
---

## AI use declaration

- [ ] I did not use any AI tool for this tutorial.
- [/] I used GitHub Copilot or another AI tool, as described below.

| Question | Tool | What I asked or accepted | What I changed or checked myself |
|2|Qwen|What PEAS are required for this question|Unfortunately nothing much|
