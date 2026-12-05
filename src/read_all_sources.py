from pathlib import Path
import pandas as pd

# Get project folder
project_root = Path(__file__).resolve().parent.parent

# Source folder
data_folder = project_root / "data" / "ingestion"


# Reusable function to read CSV
def read_csv_file(file_name):

    file_path = data_folder / file_name

    df = pd.read_csv(file_path)

    print("\nFile:", file_name)
    print("Shape:", df.shape)

    return df


# Read all five datasets
agents = read_csv_file("agents_20251017.csv")
claims = read_csv_file("claims_20251017.csv")
customers = read_csv_file("customers_20251017.csv")
payments = read_csv_file("payments_20251017.csv")
policies = read_csv_file("policies_20251017.csv")