
from pathlib import Path
import pandas as pd
import json

# Get project folder
project_root = Path(__file__).resolve().parent.parent

# Folder locations
data_folder = project_root / "data" / "ingestion"
control_folder = project_root / "config" / "control_files"

# Store validation results
validation_results = []
failed_files = []
report_data = []


# Function to validate source file
def validate_file(file_name, control_file):

    print("\n--------------------------------")
    print("Validating:", file_name)
    print("--------------------------------")

    file_status = True

    # Read JSON control file
    control_path = control_folder / control_file

    with open(control_path, "r") as file:
        control_data = json.load(file)

    # Check filename
    if control_data["file_name"] != file_name:
        print("Filename mismatch")
        file_status = False
    else:
        print("Filename matched")

    # Check file extension
    actual_extension = Path(file_name).suffix
    expected_extension = control_data["expected_extension"]

    if actual_extension == expected_extension:
        print("File extension matched")
    else:
        print("File extension mismatch")
        file_status = False

    # Read CSV file
    file_path = data_folder / file_name
    df = pd.read_csv(file_path)

    # Check row count
    actual_rows = len(df)
    expected_rows = control_data["expected_rows"]

    if actual_rows == expected_rows:
        print("Row count matched")
    else:
        print("Row count mismatch")
        file_status = False

    print("Actual rows:", actual_rows)
    print("Expected rows:", expected_rows)

    # Check column names
    actual_columns = df.columns.tolist()
    expected_columns = control_data["expected_columns"]

    if actual_columns == expected_columns:
        print("Columns matched")
    else:
        print("Column mismatch")
        file_status = False

    print("Actual columns:", actual_columns)

    # Store validation result
   # Store validation result
    if file_status:
      status = "PASS"
      validation_results.append(status)
      print("File Status: PASS")
    else:
      status = "FAIL"
      validation_results.append(status)
      failed_files.append(file_name)
      print("File Status: FAIL")

# Store report details
    report_data.append({
      "file_name": file_name,
      "status": status
    })


# Validate all five datasets
validate_file("agents_20251017.csv", "agents_20251017.json")

validate_file("claims_20251017.csv", "claims_20251017.json")

validate_file("customers_20251017.csv", "customers_20251017.json")

validate_file("payments_20251017.csv", "payments_20251017.json")

validate_file("policies_20251017.csv", "policies_20251017.json")


# Final validation summary
print("\n========== VALIDATION SUMMARY ==========")

print("Total files:", len(validation_results))
print("Passed files:", validation_results.count("PASS"))
print("Failed files:", validation_results.count("FAIL"))

# Display failed filenames
print("\n========== FAILED FILES ==========")

if len(failed_files) == 0:
    print("No failed files. All validations passed!")
else:
    for file in failed_files:
        print(file)

print("========================================")

# Create validation report
report_df = pd.DataFrame(report_data)

report_path = project_root / "data" / "reports" / "validation_report.csv"

report_df.to_csv(report_path, index=False)

print("\nValidation report saved successfully!")
print("Report location:", report_path)
