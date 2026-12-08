
from pathlib import Path
import pandas as pd
from datetime import date

from utils import INGESTION_FOLDER, PREPROCESSED_FOLDER
from audit_logger import log_activity


def preprocess_file(file_name):

    print("\nProcessing:", file_name)

    try:
        file_path = INGESTION_FOLDER / file_name

        df = pd.read_csv(file_path)

        before_count = len(df)

        df = df.drop_duplicates()

        after_count = len(df)

        df["ingestion_date"] = date.today()
        
        file_date = file_name.split("_")[-1].replace(".csv", "")

        df["file_date"] = pd.to_datetime(
            file_date,
            format="%Y%m%d"
        )

        output_name = file_name.replace(".csv", ".parquet")

        output_path = PREPROCESSED_FOLDER / output_name

        df.to_parquet(output_path, index=False)

        print("Rows before cleaning:", before_count)
        print("Rows after cleaning:", after_count)
        print("Duplicates removed:", before_count - after_count)
        print("Saved:", output_name)

        log_activity(
            "PREPROCESSING",
            "SUCCESS",
            file_name + " preprocessed successfully"
        )

        return True

    except Exception as error:

        print("Preprocessing FAILED:", error)

        log_activity(
            "PREPROCESSING",
            "FAILED",
            file_name + ": " + str(error)
        )

        return False


def preprocess_all_files():

    source_files = [
        "agents_20251017.csv",
        "claims_20251017.csv",
        "customers_20251017.csv",
        "payments_20251017.csv",
        "policies_20251017.csv"
    ]

    all_successful = True

    for file_name in source_files:

        result = preprocess_file(file_name)

        if not result:
            all_successful = False

    return all_successful


if __name__ == "__main__":

    if preprocess_all_files():
        print("\nAll files preprocessed successfully!")
    else:
        print("\nSome files failed preprocessing.")
        raise SystemExit(1)
