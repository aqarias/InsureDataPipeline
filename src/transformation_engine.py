
import pandas as pd

from utils import (
    PREPROCESSED_FOLDER,
    CURATED_FOLDER,
    SEMANTIC_FOLDER
)
from audit_logger import log_activity


def build_curated_and_semantic():

    try:
        print("\nLoading preprocessed datasets...")

        claims_df = pd.read_parquet(
            PREPROCESSED_FOLDER / "claims_20251017.parquet"
        )

        policies_df = pd.read_parquet(
            PREPROCESSED_FOLDER / "policies_20251017.parquet"
        )

        customers_df = pd.read_parquet(
            PREPROCESSED_FOLDER / "customers_20251017.parquet"
        )

        payments_df = pd.read_parquet(
            PREPROCESSED_FOLDER / "payments_20251017.parquet"
        )

        print("All datasets loaded successfully!")

        # Select required columns
        claims_df = claims_df[
            ["Claim_ID", "Policy_ID", "Claim_Amount", "Claim_Date"]
        ]

        policies_df = policies_df[
            ["Policy_ID", "Customer_ID", "Policy_Type",
             "Premium_Amount", "Start_Date"]
        ]

        customers_df = customers_df[
            ["Customer_ID", "Customer_Name", "Gender", "Age", "City"]
        ]

        payments_df = payments_df[
            ["Policy_ID", "Payment_ID", "Payment_Date", "Payment_Amount"]
        ]

        # Merge claims with policies
        curated_df = pd.merge(
            claims_df,
            policies_df,
            on="Policy_ID",
            how="left"
        )

        # Merge customer details
        curated_df = pd.merge(
            curated_df,
            customers_df,
            on="Customer_ID",
            how="left"
        )

        # Merge individual payment records
        # This creates repeated claim rows where a policy has multiple payments
        curated_df = pd.merge(
            curated_df,
            payments_df,
            on="Policy_ID",
            how="left"
        )

        print("\n========== CURATED DATA ==========")
        print("Curated rows:", len(curated_df))
        print("Unique claims:", curated_df["Claim_ID"].nunique())

        # Save enriched claims
        CURATED_FOLDER.mkdir(parents=True, exist_ok=True)

        curated_path = CURATED_FOLDER / "claims_enriched.parquet"

        curated_df.to_parquet(curated_path, index=False)

        print("Saved:", curated_path)

        # Remove repeated claims before calculating KPIs
        unique_claims = curated_df.drop_duplicates(
            subset=["Claim_ID"]
        ).copy()

        print("\n========== UNIQUE CLAIMS ==========")
        print("Unique claim rows:", len(unique_claims))
        print(
            "Total claim amount:",
            unique_claims["Claim_Amount"].sum()
        )

        # Create semantic folder
        SEMANTIC_FOLDER.mkdir(parents=True, exist_ok=True)

        # KPI 1: Policy type report
        policy_kpi = unique_claims.groupby(
            "Policy_Type",
            as_index=False
        ).agg(
            Total_Claims_Amount=("Claim_Amount", "sum"),
            Claims_Count=("Claim_ID", "nunique")
        )

        policy_kpi.to_csv(
            SEMANTIC_FOLDER / "policy_type_kpi.csv",
            index=False
        )

        print("\n========== POLICY TYPE KPI ==========")
        print(policy_kpi)

        # KPI 2: City report
        city_kpi = unique_claims.groupby(
            "City",
            as_index=False
        ).agg(
            Avg_Claim_Amount=("Claim_Amount", "mean"),
            Total_Claims_Amount=("Claim_Amount", "sum"),
            Claims_Count=("Claim_ID", "nunique")
        )

        city_kpi["Avg_Claim_Amount"] = (
            city_kpi["Avg_Claim_Amount"].round(2)
        )

        city_kpi.to_csv(
            SEMANTIC_FOLDER / "city_kpi.csv",
            index=False
        )

        print("\n========== CITY KPI ==========")
        print(city_kpi)

        log_activity(
            "TRANSFORMATION",
            "SUCCESS",
            "Curated data and both KPI reports created successfully"
        )

        return True

    except Exception as error:

        print("\nTransformation FAILED:", error)

        log_activity(
            "TRANSFORMATION",
            "FAILED",
            str(error)
        )

        return False


if __name__ == "__main__":

    if build_curated_and_semantic():
        print("\nTransformation and semantic reports completed!")
    else:
        print("\nPipeline transformation failed.")
        raise SystemExit(1)
