# T02 · Answers

**Name: Edmund Ng Wen Xuan**
**Student ID: QIU202507-008558**
**Course code: BCS2044**

## Question 1 · Check results

PASS  Importing src.cleaning prints nothing
PASS  Returns a pandas DataFrame
PASS  The original DataFrame is unchanged
PASS  Same rows and columns as the input
PASS  age: no missing values left
PASS  age: every value is between 15 and 80
PASS  age: valid values are kept
PASS  age: invalid or missing values become the median (21.5)
PASS  hours_studied: no missing values left
PASS  hours_studied: every value is between 0 and 24
PASS  hours_studied: valid values are kept
PASS  hours_studied: invalid or missing values become the median (5.0)
PASS  exam_score: no missing values left
PASS  exam_score: every value is between 0 and 100
PASS  exam_score: valid values are kept
PASS  exam_score: invalid or missing values become the median (69.0)
PASS  preferred_language: missing values become 'Not stated'

17 of 17 checks passed.
## Question 2 · Using it in the notebook

11 cells changed
Yes.

## Question 3 · Explain it

1. Two advantages of having `clean_students` in `src/cleaning.py`:

   It is easier to maintain as it's not in any of the folders

2. Why `check_cleaning.py` could not test the original Exercise 4 cell in the same way:

   Because the original exercise 4 was written in the notebook, so it cannot impor the functions. It can import and test only by moving it into src/cleaning.py

3. What `%autoreload 2` does, and when you would notice the difference:

   automatically reload the imported python modulle when their code is changed. it ran the notebook without restarting it

4. One piece of Wk2b work that should stay in the notebook, and why:

   the plots and data visuzliation should stay in the notebook because its easier to understand the data.

---

## AI use declaration

Tick one and describe briefly. Be honest: using AI is allowed, hiding it is not.

- [ ] I did not use any AI tool for this tutorial.
- [x] I used GitHub Copilot or another AI tool, as described below.

| Question | Tool | What I asked or accepted | What I changed or checked myself |
|3|QWen |i asked it the differences between jupyter notebook and standard coding|understood the code|
| 2| Qwen| I asked it how to run the jupyter notebook in visual studio code|checked how to run all & restart |
