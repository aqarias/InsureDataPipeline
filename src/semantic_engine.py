
from pathlib import Path
import pandas as pd

# Get project folder
project_root = Path(__file__).resolve().parent.parent

# Define folder locations
curated_folder = project_root / "data" / "curated"
semantic_folder = project_root / "data" / "semantic"

# Create semantic folder if it does not exist
semantic_folder.mkdir(parents=True, exist_ok=True)

# Read curated dataset
curated_path = curated_folder / "curated_insurance_data.parquet"

curated_df = pd.read_parquet(curated_path)

print("Curated dataset loaded successfully")
print("Dataset shape:", curated_df.shape)


# KPI 1: Policy-wise claim report
policy_kpi_df = curated_df.groupby(
    "Policy_Type",
    as_index=False
).agg(
    Total_Claims_Amount=("Claim_Amount", "sum"),
    Claims_Count=("Claim_ID", "count")
)

# KPI 2: City-wise claim report
city_kpi_df = curated_df.groupby(
    "City",
    as_index=False
).agg(
    Total_Claims_Amount=("Claim_Amount", "sum"),
    Avg_Claim_Amount=("Claim_Amount", "mean"),
    Claims_Count=("Claim_ID", "count")
)

# Display reports
print("\n========== POLICY-WISE KPI ==========")
print(policy_kpi_df)

print("\n========== CITY-WISE KPI ==========")
print(city_kpi_df)


# Save policy-wise KPI report
policy_output_path = semantic_folder / "policy_wise_kpi.parquet"

policy_kpi_df.to_parquet(
    policy_output_path,
    index=False
)

# Save city-wise KPI report
city_output_path = semantic_folder / "city_wise_kpi.parquet"

city_kpi_df.to_parquet(
    city_output_path,
    index=False
)

print("\n========== SEMANTIC REPORTS SAVED ==========")
print("Policy KPI saved:", policy_output_path)
print("City KPI saved:", city_output_path)


# Verify saved semantic reports
print("\n========== VERIFY SEMANTIC REPORTS ==========")

saved_policy_df = pd.read_parquet(
    semantic_folder / "policy_wise_kpi.parquet"
)

saved_city_df = pd.read_parquet(
    semantic_folder / "city_wise_kpi.parquet"
)

print("\nPolicy KPI shape:", saved_policy_df.shape)
print("City KPI shape:", saved_city_df.shape)

print("\nPolicy KPI columns:")
print(saved_policy_df.columns.tolist())

print("\nCity KPI columns:")
print(saved_city_df.columns.tolist())

print("\nSemantic reports verified successfully!")
