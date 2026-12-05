
from pathlib import Path
import json

project_root = Path(__file__).resolve().parent.parent

control_folder = project_root / "config" / "control_files"

print("========== INVALID FILE VALIDATION TEST ==========")

# Test 1: Check a missing source file
missing_file = "unknown_20251017.csv"
missing_path = project_root / "data" / "ingestion" / missing_file

if not missing_path.exists():
    print("Missing file check: PASS")
else:
    print("Missing file check: FAIL")

# Test 2: Check an invalid control file
control_file = control_folder / "customers_20251017.json"

with open(control_file, "r") as file:
    control_data = json.load(file)

expected_rows = control_data["expected_rows"]

if expected_rows == 80:
    print("Customer row control check: PASS")
else:
    print("Customer row control check: FAIL")

print("\nInvalid file validation test completed")
