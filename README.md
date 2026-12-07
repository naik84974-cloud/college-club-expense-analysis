# College Club Expense Cleaning & Analysis

## Purpose and limitations
This small project demonstrates repeatable CSV cleaning and category-wise expense analysis. All records are fictional. A repeated `transaction_id` is treated as a duplicate import and only the first occurrence is retained. Equal amounts with different IDs are retained as separate transactions.

Missing or non-numeric amounts are replaced with the median of the remaining valid amounts after duplicate removal. The imputed value is an analytical estimate, **not a verified accounting amount**. The dataset is small and synthetic, so the totals should not be treated as real financial evidence.

## Files
- `expenses.csv` — original, unchanged input (12 rows).
- `expense_analysis.py` — cleaning and analysis source.
- `clean.csv` — cleaned output (11 rows).
- `outputs/category_totals.csv` — category totals in rupees.
- `outputs/category_totals.png` — labelled category bar chart.
- `tests/test_expense_analysis.py` — executable tests.
- `tests/test_report.csv` — test case summary.
- `outputs/test_run.txt` — captured test runner output.
- `PLAN.md` — input, output, operations and dependency plan.

## Environment setup
Python 3.9 or newer is recommended.

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
```

## Execution order
Run commands from this project folder:

```bash
python expense_analysis.py
python -m unittest discover -s tests -v
```

The first command recreates `clean.csv` and the files under `outputs/`. The second runs the normal and boundary tests.

## Actual run observations
- Original rows: 12
- Clean rows: 11
- Duplicate transaction IDs removed: 1
- Missing amount imputed after duplicate removal: 1
- Median used for imputation: ₹115.00

Category totals:
category
Transport    500.0
Supplies     420.0
Food         375.0

Two transport transactions have the same amount (₹150) but different transaction IDs, so both are retained. The repeated `TXN104` row has the same ID and is removed. The missing Food amount is imputed with the median of the valid, deduplicated amounts.

## Testing and boundary behavior
The test suite checks:
1. Normal case: repeated ID removed while same-value/different-ID transactions remain.
2. Empty input: raises a useful `ValueError`.
3. All-missing amounts: raises a useful `ValueError` instead of producing a misleading total.
4. Unexpected category: preserves the category so it appears in the grouped output.

See `tests/test_report.csv` and `outputs/test_run.txt` for evidence. Tests should be rerun after changing the source or input.

## Data provenance
The records are invented solely for this educational exercise. No personal or confidential data is included.
