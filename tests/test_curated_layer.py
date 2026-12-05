
from pathlib import Path
import pandas as pd

project_root = Path(__file__).resolve().parent.parent

curated_folder = project_root / "data" / "curated"

print("========== CURATED LAYER TEST ==========")

# Check claims dataset
claims_path = curated_folder / "curated_insurance_data.parquet"
claims_df = pd.read_parquet(claims_path)

print("\nClaims dataset:")
print("File exists: YES")
print("Rows:", len(claims_df))
print("Columns:", len(claims_df.columns))

# Check payments dataset
payments_path = curated_folder / "curated_payments.parquet"
payments_df = pd.read_parquet(payments_path)

print("\nPayments dataset:")
print("File exists: YES")
print("Rows:", len(payments_df))
print("Columns:", len(payments_df.columns))

# Final checks
if len(claims_df) == 182 and len(payments_df) == 182:
    print("\nCURATED LAYER TEST: PASSED")
else:
    print("\nCURATED LAYER TEST: FAILED")
