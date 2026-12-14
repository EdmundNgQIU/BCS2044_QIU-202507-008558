# T00 · Answers

**Name: Edmund Ng Wen Xuan**
**Student ID: QIU202507-008558**
**Course code: BCS2044**

## Question 1 · Environment check

Python 3.14.10  (C:\Users\hokit\AI Class\Tutorial 1\BCS2044_QIU-202507-008558\.venv\Scripts\python.exe)
  numpy       2.5.5
  pandas      3.1.2
  matplotlib  3.11.2
  seaborn     0.13.2
  sklearn     1.9.1
  dotenv      installed

AI laboratory environment is ready.

## Question 2 · Check results

PASS  percept=('A', 'Dirty')  expected='Suck'  got='Suck'
PASS  percept=('A', 'Clean')  expected='Right'  got='Right'
PASS  percept=('B', 'Dirty')  expected='Suck'  got='Suck'
PASS  percept=('B', 'Clean')  expected='Left'  got='Left'


## Question 3 · Explain it

1. Why is this a simple reflex agent and not a model-based agent?

   It is a simple reflex agent because it only selects action based on what it percepts using if then rules. It has no internal state or memory.

2. A situation where the agent behaves badly, and the extra information that would fix it:

    If both squares A and B are already clean, the agent will endlessly oscillate back and forth (A -> Right -> B -> Left -> A...). Because it has no memory, it doesn't know it has already checked both squares and doesn't know when to stop
---

## AI use declaration

Tick one and describe briefly. Be honest: using AI is allowed, hiding it is not.

- [ ] I did not use any AI tool for this tutorial.
- [x] I used GitHub Copilot or another AI tool, as described below.

| Question | Tool | What I asked or accepted | What I changed or checked myself |
|2|Qwen|Asked it to produce code to finish agent.py|I checked the code and understood it myself|
| | | | |
