
from pathlib import Path
import pandas as pd
from datetime import date

# Get project folder
project_root = Path(__file__).resolve().parent.parent

# Define folder locations
data_folder = project_root / "data" / "ingestion"
preprocessed_folder = project_root / "data" / "preprocessed"

# Create preprocessed folder if it does not exist
preprocessed_folder.mkdir(parents=True, exist_ok=True)


# Function to read source CSV file
def read_source_file(file_name):

    file_path = data_folder / file_name

    df = pd.read_csv(file_path)

    print("File loaded successfully:", file_name)
    print("Dataset shape:", df.shape)

    return df


# Function to remove duplicate records
def remove_duplicates(df):

    before_count = len(df)

    df = df.drop_duplicates()

    after_count = len(df)

    removed_count = before_count - after_count

    print("Rows before cleaning:", before_count)
    print("Rows after cleaning:", after_count)
    print("Duplicates removed:", removed_count)

    return df


# Function to add ingestion date
def add_ingestion_date(df):

    df["ingestion_date"] = date.today()

    print("Ingestion date added successfully")

    return df


# Function to add file date
def add_file_date(df, file_name):

    file_date = file_name.split("_")[-1].replace(".csv", "")

    df["file_date"] = pd.to_datetime(
        file_date,
        format="%Y%m%d"
    )

    print("File date added successfully")

    return df


# Function to save preprocessed data
def save_preprocessed_file(df, file_name):

    output_name = file_name.replace(".csv", ".parquet")

    output_path = preprocessed_folder / output_name

    df.to_parquet(output_path, index=False)

    print("File saved successfully:", output_name)


# List of all source files
source_files = [
    "agents_20251017.csv",
    "claims_20251017.csv",
    "customers_20251017.csv",
    "payments_20251017.csv",
    "policies_20251017.csv"
]

# Process all source files
for file_name in source_files:

    print("\n==============================")
    print("Processing:", file_name)
    print("==============================")

    df = read_source_file(file_name)

    df = remove_duplicates(df)

    df = add_ingestion_date(df)

    df = add_file_date(df, file_name)

    save_preprocessed_file(df, file_name)

    print("Final dataset shape:", df.shape)