import unittest
import pandas as pd
from expense_analysis import clean_expenses

class ExpenseCleaningTests(unittest.TestCase):
    def test_normal_case_removes_only_repeated_id(self):
        data = pd.DataFrame([
            ["A1", "Food", "50"], ["A2", "Food", "50"],
            ["A1", "Food", "50"], ["A3", "Travel", ""],
        ], columns=["transaction_id", "category", "amount"])
        cleaned, audit = clean_expenses(data)
        self.assertEqual(len(cleaned), 3)
        self.assertEqual(audit["duplicate_ids_removed"], 1)
        self.assertEqual(cleaned.loc[cleaned.transaction_id == "A2", "amount"].iloc[0], 50)
        self.assertEqual(cleaned["amount"].isna().sum(), 0)

    def test_empty_table_fails_clearly(self):
        data = pd.DataFrame(columns=["transaction_id", "category", "amount"])
        with self.assertRaisesRegex(ValueError, "empty"):
            clean_expenses(data)

    def test_all_missing_amounts_fails_clearly(self):
        data = pd.DataFrame([
            ["A1", "Food", ""], ["A2", "Travel", None]
        ], columns=["transaction_id", "category", "amount"])
        with self.assertRaisesRegex(ValueError, "All amounts"):
            clean_expenses(data)

    def test_unexpected_category_is_preserved(self):
        data = pd.DataFrame([
            ["A1", "Miscellaneous", "35"], ["A2", "Food", "20"]
        ], columns=["transaction_id", "category", "amount"])
        cleaned, _ = clean_expenses(data)
        self.assertIn("Miscellaneous", set(cleaned["category"]))

if __name__ == "__main__":
    unittest.main(verbosity=2)
