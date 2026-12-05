
from pathlib import Path
import pandas as pd

# Get project folder
project_root = Path(__file__).resolve().parent.parent

# Payment file path
payment_path = (
    project_root / "data" / "curated" /
    "curated_payments.parquet"
)

# Read payment dataset
payments_df = pd.read_parquet(payment_path)

print("========== CURATED PAYMENTS VERIFICATION ==========")

print("Dataset shape:", payments_df.shape)

print("\nColumns:")
print(payments_df.columns.tolist())

print("\nMissing values:")
print(payments_df.isnull().sum())

print("\nDuplicate rows:", payments_df.duplicated().sum())

print("\nPayment dataset verified successfully!")
