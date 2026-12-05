
from pathlib import Path
import pandas as pd

project_root = Path(__file__).resolve().parent.parent

file_path = (
    project_root / "data" / "curated" /
    "curated_insurance_data.parquet"
)

curated_df = pd.read_parquet(file_path)

print("========== ALL CURATED COLUMNS ==========")

for number, column in enumerate(curated_df.columns, start=1):
    print(number, "-", column)

print("\nTotal columns:", len(curated_df.columns))
print("Dataset shape:", curated_df.shape)


# Save detailed curated payment records separately

curated_payments_df = payments_df.copy()

payment_output_path = (
     curated_folder / "curated_payments.parquet"
)

curated_payments_df.to_parquet(
    payment_output_path,
    index=False
)

print("\n========== CURATED PAYMENT DETAILS ==========")
print("Payment records:", len(curated_payments_df))
print("Payment columns:", curated_payments_df.columns.tolist())
print("Payment file saved successfully!")
