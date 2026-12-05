
from pathlib import Path
import subprocess
import sys
import pandas as pd

from audit_logger import log_activity
from retention_manager import archive_file, log_retention

# Get project folder
project_root = Path(__file__).resolve().parent.parent

# Define source files
source_files = [
    "agents_20251017.csv",
    "claims_20251017.csv",
    "customers_20251017.csv",
    "payments_20251017.csv",
    "policies_20251017.csv"
]


# Function to run another Python script
def run_script(script_name):

    script_path = project_root / "src" / script_name

    print("\nRunning:", script_name)

    subprocess.run(
        [sys.executable, str(script_path)],
        cwd=project_root,
        check=True
    )

    log_activity(
        script_name,
        "SUCCESS",
        "Script completed successfully"
    )


# Main pipeline
def run_pipeline():

    print("\n========== INSURE DATA PIPELINE ==========")

    try:

        # Step 1: Check source file availability
        ingestion_folder = project_root / "data" / "ingestion"

        missing_files = []

        for file_name in source_files:

            file_path = ingestion_folder / file_name

            if not file_path.exists():
                missing_files.append(file_name)

        if missing_files:
            raise FileNotFoundError(
                "Missing source files: " + ", ".join(missing_files)
            )

        print("Source file availability check: PASSED")

        # Step 2: Validate source files
        run_script("validate_source.py")

        # Check validation report
        report_path = (
            project_root / "data" / "reports" /
            "validation_report.csv"
        )

        report_df = pd.read_csv(report_path)

        if not (report_df["status"] == "PASS").all():
            raise ValueError("Source file validation failed")

        # Step 3: Preprocessing
        run_script("preprocessing_engine.py")

        # Step 4: Curated transformation
        run_script("transformation_engine.py")

        # Step 5: Semantic reports
        run_script("semantic_engine.py")

        # Step 6: Archive source files
        for file_name in source_files:

            status = archive_file(file_name)

            if status:
                log_retention(file_name, "SUCCESS")
            else:
                raise FileNotFoundError(file_name)

        # Step 7: Log successful execution
        log_activity(
            "MAIN_PIPELINE",
            "SUCCESS",
            "Complete pipeline executed successfully"
        )

        print("\n========== PIPELINE EXECUTION SUMMARY ==========")

        print("Pipeline status: SUCCESS")  
        print("Source files processed:", len(source_files))
        print("Preprocessing: COMPLETED")
        print("Curated transformation: COMPLETED")
        print("Semantic reporting: COMPLETED")
        print("Archiving: COMPLETED")

        print("\n========== PIPELINE COMPLETED ==========")


    except Exception as error:

        log_activity(
            "MAIN_PIPELINE",
            "FAILED",
            str(error)
        )

        print("\nPIPELINE FAILED:", error)


if __name__ == "__main__":
    run_pipeline()
