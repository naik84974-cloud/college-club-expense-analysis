from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

INPUT_FILE = Path("expenses.csv")
OUTPUT_DIR = Path("outputs")
CLEAN_FILE = Path("clean.csv")
SUMMARY_FILE = OUTPUT_DIR / "category_totals.csv"
CHART_FILE = OUTPUT_DIR / "category_totals.png"

def clean_expenses(data: pd.DataFrame):
    """Validate, deduplicate by transaction ID, and impute missing amounts."""
    required = {"transaction_id", "category", "amount"}
    missing_columns = required - set(data.columns)
    if missing_columns:
        raise ValueError(f"Missing required columns: {sorted(missing_columns)}")
    if data.empty:
        raise ValueError("Input table is empty.")
    if data["transaction_id"].isna().any():
        raise ValueError("Transaction IDs cannot be missing.")
    if data["category"].isna().any():
        raise ValueError("Categories cannot be missing.")

    result = data.copy()
    original_rows = len(result)
    result["amount"] = pd.to_numeric(result["amount"], errors="coerce")
    invalid_count = int(result["amount"].isna().sum())

    # Keep the first occurrence of each transaction ID; repeated IDs are treated
    # as duplicate imports. Equal amounts with different IDs remain valid.
    duplicate_count = int(result.duplicated(subset=["transaction_id"], keep="first").sum())
    result = result.drop_duplicates(subset=["transaction_id"], keep="first").copy()

    if result["amount"].isna().all():
        raise ValueError("All amounts are missing or non-numeric; median imputation is impossible.")

    median_amount = float(result["amount"].median())
    result["amount"] = result["amount"].fillna(median_amount)
    result["amount"] = result["amount"].round(2)

    audit = {
        "original_rows": original_rows,
        "duplicate_ids_removed": duplicate_count,
        "missing_or_non_numeric_amounts_before_deduplication": invalid_count,
        "clean_rows": len(result),
        "imputation_median": median_amount,
    }
    return result, audit

def create_outputs(cleaned: pd.DataFrame):
    OUTPUT_DIR.mkdir(exist_ok=True)
    cleaned.to_csv(CLEAN_FILE, index=False)
    totals = cleaned.groupby("category", dropna=False)["amount"].sum().sort_values(ascending=False)
    totals.rename("total_amount").to_csv(SUMMARY_FILE)

    ax = totals.plot(kind="bar", figsize=(8, 5), rot=0)
    ax.set_title("College Club Expenses by Category")
    ax.set_xlabel("Expense category")
    ax.set_ylabel("Total expense (₹)")
    ax.grid(axis="y", alpha=0.25)
    for container in ax.containers:
        ax.bar_label(container, fmt="₹%.0f", padding=3)
    plt.tight_layout()
    plt.savefig(CHART_FILE, dpi=160)
    plt.close()
    return totals

def main():
    if not INPUT_FILE.exists():
        raise FileNotFoundError(f"Could not find {INPUT_FILE}. Run this script from the project folder.")
    original = pd.read_csv(INPUT_FILE, dtype={"transaction_id": "string", "category": "string"})
    print(f"Input rows: {len(original)}")
    print(f"Missing amount cells: {original['amount'].isna().sum() + (original['amount'].astype(str).str.strip() == '').sum()}")
    cleaned, audit = clean_expenses(original)
    totals = create_outputs(cleaned)
    print("\nCleaning summary:")
    for key, value in audit.items():
        print(f"- {key}: {value}")
    print("\nCategory totals (₹):")
    print(totals.to_string())
    print(f"\nSaved: {CLEAN_FILE}, {SUMMARY_FILE}, {CHART_FILE}")

if __name__ == "__main__":
    main()
