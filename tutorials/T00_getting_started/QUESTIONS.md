# T00 · Getting started with GitHub, VS Code and Copilot

**Goal:** practise the full tutorial workflow once, before the real tutorials start. You will run the environment check, write one small function with help from GitHub Copilot, explain it, and submit through a pull request.

**Time:** about 45 minutes. **Work:** individual.

---

## Before you start

1. Your repository was created from the lecturer template and is **private**, with `siewkienmah` added as a collaborator.
2. `.venv` is active (the terminal starts with `(.venv)`) and `python src\environment_check.py` says the environment is ready.
3. You are signed in to GitHub in VS Code, so Copilot is available (Copilot icon in the status bar).
4. Create a branch for this tutorial:

```powershell
git switch main
git pull
git switch -c t00
```

---

## Question 1 · Environment check

Run `python src\environment_check.py`. Copy the full output into **Question 1** of `ANSWERS.md`.

## Question 2 · A simple reflex vacuum agent

Open `agent.py` in this folder. Complete the function `reflex_vacuum_agent(location, status)` from Week 1a:

- If the current square is `"Dirty"`, return `"Suck"`.
- Otherwise, if the agent is at `"A"`, return `"Right"`.
- Otherwise, if the agent is at `"B"`, return `"Left"`.

Try writing it yourself first. Then you may use Copilot, for example by typing a comment and accepting an inline suggestion, or by asking Copilot Chat for a **hint**.

Check your function:

```powershell
python tutorials\T00_getting_started\check_agent.py
```

All four checks must pass. Paste the output into **Question 2** of `ANSWERS.md`.

## Question 3 · Explain it

In `ANSWERS.md`, answer in your own words:

1. Why is this a **simple reflex** agent and not a model-based agent?
2. Describe one situation where this agent behaves badly, and say what extra information would fix it.

You may ask Copilot Chat to explain, but write the answer yourself.

## Question 4 · Submit with a pull request

1. Fill in the **AI use declaration** at the end of `ANSWERS.md`.
2. Commit and push your branch:

```powershell
git add .
git commit -m "Complete T00 getting started"
git push -u origin t00
```

3. On GitHub, open a pull request from `t00` into `main` of **your own repository**. Complete the checklist and request **siewkienmah** as reviewer.

