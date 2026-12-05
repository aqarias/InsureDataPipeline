from pathlib import Path
import pandas as pd

# Get project folder
project_root = Path(__file__).resolve().parent.parent

# Define preprocessed folder
preprocessed_folder = project_root / "data" / "preprocessed"

# List of Parquet files
parquet_files = [
    "agents_20251017.parquet",
    "claims_20251017.parquet",
    "customers_20251017.parquet",
    "payments_20251017.parquet",
    "policies_20251017.parquet"
]

# Read and verify Parquet files
for file_name in parquet_files:

    file_path = preprocessed_folder / file_name

    df = pd.read_parquet(file_path)

    print("\nFile:", file_name)
    print("Shape:", df.shape)
    print("Columns:", df.columns.tolist())
    print("File readable: YES")