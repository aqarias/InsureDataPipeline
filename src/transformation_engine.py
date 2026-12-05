from pathlib import Path
import pandas as pd
# Get project folder
project_root = Path(__file__).resolve().parent.parent

# Define folder locations
preprocessed_folder = project_root / "data" / "preprocessed"
curated_folder = project_root / "data" / "curated"

# Create curated folder if it does not exist
curated_folder.mkdir(parents=True, exist_ok=True)

# Function to read preprocessed Parquet files
def read_preprocessed_file(file_name):

    file_path = preprocessed_folder / file_name

    df = pd.read_parquet(file_path)

    print("File loaded successfully:", file_name)
    print("Dataset shape:", df.shape)

    return df

# Test reading claims dataset
claims_df = read_preprocessed_file("claims_20251017.parquet")

print("\nFirst five records:")
print(claims_df.head())

# Load all four preprocessed datasets

claims_df = read_preprocessed_file(
    "claims_20251017.parquet"
)

policies_df = read_preprocessed_file(
    "policies_20251017.parquet"
)

customers_df = read_preprocessed_file(
    "customers_20251017.parquet"
)

payments_df = read_preprocessed_file(
    "payments_20251017.parquet"
)


# Display dataset shapes
print("\n========== DATASET SUMMARY ==========")

print("Claims:", claims_df.shape)
print("Policies:", policies_df.shape)
print("Customers:", customers_df.shape)
print("Payments:", payments_df.shape)

# Check Policy_ID relationship

matched_claims = claims_df["Policy_ID"].isin(
    policies_df["Policy_ID"]
).sum()

unmatched_claims = len(claims_df) - matched_claims

print("\n========== POLICY RELATIONSHIP CHECK ==========")

print("Total claims:", len(claims_df))
print("Matched claims:", matched_claims)
print("Unmatched claims:", unmatched_claims)

# Merge claims with policies
claims_policies_df = pd.merge(
    claims_df,
    policies_df,
    on="Policy_ID",
    how="left"
)

print("\n========== CLAIMS AND POLICIES MERGE ==========")

print("Merged dataset shape:", claims_policies_df.shape)

print("\nFirst five records:")
print(claims_policies_df.head())

# Check Customer_ID relationship

matched_customers = claims_policies_df["Customer_ID"].isin(
    customers_df["Customer_ID"]
).sum()

unmatched_customers = len(claims_policies_df) - matched_customers

print("\n========== CUSTOMER RELATIONSHIP CHECK ==========")

print("Total records:", len(claims_policies_df))
print("Matched customers:", matched_customers)
print("Unmatched customers:", unmatched_customers)

# Remove duplicate date metadata from policies
claims_policies_df = claims_policies_df.drop(
    columns=["ingestion_date_y", "file_date_y"]
)

# Select required customer columns
customers_for_merge = customers_df[
    ["Customer_ID", "Customer_Name", "Gender", "Age", "City"]
]

# Merge claims, policies and customers
curated_df = pd.merge(
    claims_policies_df,
    customers_for_merge,
    on="Customer_ID",
    how="left"
)

print("\n========== CUSTOMER MERGE ==========")

print("Curated dataset shape:", curated_df.shape)

print("\nFirst five records:")
print(curated_df.head())

# Check Payment and Policy relationship

matched_payments = payments_df["Policy_ID"].isin(
    policies_df["Policy_ID"]
).sum()

unmatched_payments = len(payments_df) - matched_payments

print("\n========== PAYMENT RELATIONSHIP CHECK ==========")

print("Total payments:", len(payments_df))
print("Matched payments:", matched_payments)
print("Unmatched payments:", unmatched_payments)

# Aggregate payments by Policy_ID
payments_agg_df = payments_df.groupby(
    "Policy_ID",
    as_index=False
).agg(
    Total_Payment_Amount=("Payment_Amount", "sum"),
    Payment_Count=("Payment_ID", "count")
)

print("\n========== PAYMENT AGGREGATION ==========")

print("Original payment rows:", len(payments_df))
print("Aggregated policy rows:", len(payments_agg_df))

print("\nFirst five records:")
print(payments_agg_df.head())

# Merge aggregated payments with curated data
curated_df = pd.merge(
    curated_df,
    payments_agg_df,
    on="Policy_ID",
    how="left"
)

print("\n========== FINAL CURATED MERGE ==========")

print("Curated dataset shape:", curated_df.shape)

print("\nFirst five records:")
print(curated_df.head())

# Check missing values in curated dataset
print("\n========== CURATED DATA QUALITY CHECK ==========")

print("\nMissing values in each column:")
print(curated_df.isnull().sum())

print("\nTotal missing values:", curated_df.isnull().sum().sum())

print("\nDuplicate rows:", curated_df.duplicated().sum())

# Save final curated dataset
curated_path = curated_folder / "curated_insurance_data.parquet"

curated_df.to_parquet(curated_path, index=False)

print("\nCurated dataset saved successfully!")
print("File location:", curated_path)
print("Final dataset shape:", curated_df.shape)


# Read original payment dataset
payments_df = read_preprocessed_file(
    "payments_20251017.parquet"
)

# Save detailed curated payment records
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
