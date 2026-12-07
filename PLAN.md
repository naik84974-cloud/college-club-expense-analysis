# Implementation plan

- **Input:** `expenses.csv`, a fictional 12-row club expense table with transaction ID, category and amount.
- **Outputs:** `clean.csv`, `outputs/category_totals.csv`, `outputs/category_totals.png`, and test evidence.
- **Operation order:** read and inspect raw rows -> convert amount to numeric -> remove repeated transaction IDs (keep first) -> calculate median from remaining valid amounts -> impute missing values -> save clean table -> group by category -> save totals and chart -> run boundary tests.
- **Dependencies:** Python 3.9+; pandas; matplotlib. NumPy is a transitive dependency of Pandas/Matplotlib and is not directly required by this implementation.
- **Duplicate rule:** transaction ID is the transaction identity. Same amount with a different ID is not a duplicate.
- **Imputation policy:** replace missing/non-numeric amounts with the median of valid amounts after duplicate removal. This creates an analysis estimate, not a verified accounting value.
