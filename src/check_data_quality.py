from read_all_sources import (
    agents, claims, customers, payments, policies
)

datasets = {
    "Agents": agents,
    "Claims": claims,
    "Customers": customers,
    "Payments": payments,
    "Policies": policies
}

for name, df in datasets.items():

    print("\nDataset:", name)

    print("Missing values:")
    print(df.isnull().sum())

    print("Duplicate rows:")
    print(df.duplicated().sum())

    id_columns = {
    "Agents": ("agents", "Agent_ID"),
    "Claims": ("claims", "Claim_ID"),
    "Customers": ("customers", "Customer_ID"),
    "Payments": ("payments", "Payment_ID"),
    "Policies": ("policies", "Policy_ID")
}

dataframes = {
    "agents": agents,
    "claims": claims,
    "customers": customers,
    "payments": payments,
    "policies": policies
}

for name, (key, column) in id_columns.items():

    duplicate_ids = dataframes[key][column].duplicated().sum()

    print(name, "duplicate IDs:", duplicate_ids)