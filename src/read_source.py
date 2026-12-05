
from pathlib import Path
import pandas as pd

# Get the main project folder
project_root = Path(__file__).resolve().parent.parent

# Locate the customer CSV file
file_path = project_root / "data" / "ingestion" / "customers_20251017.csv"

# Read CSV file using Pandas
customers_df = pd.read_csv(file_path)

# Display first 5 records
print("First 5 customer records:")
print(customers_df.head())

# Display number of rows and columns
print("\nDataset shape:")
print(customers_df.shape)

# Display column names
print("\nColumn names:")
print(customers_df.columns.tolist())

# Display data types
print("\nData types:")
print(customers_df.dtypes)
