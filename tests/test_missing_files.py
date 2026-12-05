
from pathlib import Path

# Get project folder
project_root = Path(__file__).resolve().parent.parent

# Source folder
ingestion_folder = project_root / "data" / "ingestion"

# Expected source files
source_files = [
    "agents_20251017.csv",
    "claims_20251017.csv",
    "customers_20251017.csv",
    "payments_20251017.csv",
    "policies_20251017.csv"
]

print("========== MISSING FILE TEST ==========")

missing_files = []

for file_name in source_files:

    file_path = ingestion_folder / file_name

    if not file_path.exists():
        missing_files.append(file_name)

if missing_files:
    print("Missing files detected:")
    for file_name in missing_files:
        print("-", file_name)
else:
    print("All source files are available")

print("\nMissing file detection test completed")
