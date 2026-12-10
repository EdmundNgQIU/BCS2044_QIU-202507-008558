"""Reusable data-cleaning helpers for the student datasets.

T02 Question 1: copy this file to src/cleaning.py, then complete
clean_students so it does the same job as Wk2b Exercise 4.

Notebooks and scripts then reuse it with:

    from src.cleaning import clean_students
"""

import numpy as np
import pandas as pd

# Valid ranges from Wk2b Exercise 3. In a real project every rule
# must be justified with domain knowledge.
RULES = {
    "age": (15, 80),
    "hours_studied": (0, 24),
    "exam_score": (0, 100),
}


def clean_students(df: pd.DataFrame) -> pd.DataFrame:
    """Return a cleaned copy of the student DataFrame.

    1. In each RULES column, values outside the valid range become NaN.
    2. Missing values in each RULES column are filled with that column's median.
    3. Missing preferred_language values become "Not stated".

    The DataFrame passed in must NOT be changed.
    """
    # TODO: make a copy of df, so the original is not changed.
    # TODO: for each column in RULES, set out-of-range values to np.nan.
    # TODO: fill the missing values in each RULES column with its median.
    # TODO: fill missing preferred_language values with "Not stated".
    # TODO: return the cleaned copy.

    """Return a cleaned copy of the student DataFrame."""
    # 1. Make a copy so the original is not changed
    result = df.copy()

    # 2. For each RULES column, set out-of-range values to NaN
    for col, (lo, hi) in RULES.items():
        mask = ~result[col].between(lo, hi)
        result.loc[mask, col] = np.nan

    # 3. Fill missing values in each RULES column with its median
    for col in RULES:
        median_val = result[col].median()
        result[col] = result[col].fillna(median_val)

    # 4. Fill missing preferred_language with "Not stated"
    result["preferred_language"] = result["preferred_language"].fillna("Not stated")

    # 5. Return the cleaned copy
    return result

    raise NotImplementedError("Complete clean_students in src/cleaning.py")


if __name__ == "__main__":
    # Runs only with:  python src/cleaning.py
    # Importing this file from a notebook does NOT run this part.
    from pathlib import Path

    data_path = Path(__file__).resolve().parents[1] / "data" / "students_messy.csv"
    cleaned = clean_students(pd.read_csv(data_path))
    print(cleaned.describe())
