
from pathlib import Path
import pandas as pd
import json

from utils import INGESTION_FOLDER, CONTROL_FOLDER
from audit_logger import log_activity


def validate_file(file_name, control_file):

    print("\nValidating:", file_name)

    file_path = INGESTION_FOLDER / file_name
    control_path = CONTROL_FOLDER / control_file

    try:
        # Check source file
        if not file_path.exists():
            raise FileNotFoundError(file_name)

        # Check control file
        if not control_path.exists():
            raise FileNotFoundError(control_file)

        # Read JSON control file
        with open(control_path, "r") as file:
            control_data = json.load(file)

        # Read CSV
        df = pd.read_csv(file_path)

        # Validate filename
        if control_data["file_name"] != file_name:
            raise ValueError("Filename mismatch")

        # Validate extension
        if file_path.suffix != control_data["expected_extension"]:
            raise ValueError("File extension mismatch")

        # Validate row count
        if len(df) != control_data["expected_rows"]:
            raise ValueError("Row count mismatch")

        # Validate columns
        if df.columns.tolist() != control_data["expected_columns"]:
            raise ValueError("Column mismatch")

        print("Validation PASSED")

        log_activity(
            "INGESTION",
            "SUCCESS",
            file_name + " validated successfully"
        )

        return True

    except Exception as error:

        print("Validation FAILED:", error)

        log_activity(
            "INGESTION",
            "FAILED",
            file_name + ": " + str(error)
        )

        return False


def validate_all_files():

    source_files = [
        "agents_20251017.csv",
        "claims_20251017.csv",
        "customers_20251017.csv",
        "payments_20251017.csv",
        "policies_20251017.csv"
    ]

    all_valid = True

    for file_name in source_files:

        control_file = file_name.replace(".csv", ".json")

        result = validate_file(file_name, control_file)

        if not result:
            all_valid = False

    return all_valid


if __name__ == "__main__":

    if validate_all_files():
        print("\nAll source files validated successfully!")
    else:
        print("\nSome source files failed validation.")
        raise SystemExit(1)
