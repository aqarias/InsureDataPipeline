
from utils import create_folders
from audit_logger import log_activity
from ingestion_manager import validate_all_files
from preprocessing_engine import preprocess_all_files
from transformation_engine import build_curated_and_semantic
from retention_manager import archive_file, restore_source_files


def run_pipeline():

    print("\n========== INSURE DATA PIPELINE ==========")

    try:

        # Step 1: Create required folders
        create_folders()

        # Restore source CSV files if ingestion folder is empty
        if not restore_source_files():
           raise ValueError("Source file restoration failed")

        # Step 2: Ingestion and validation
        print("\nSTEP 1: INGESTION")

        if not validate_all_files():
            raise ValueError("Source file validation failed")

        # Step 3: Preprocessing
        print("\nSTEP 2: PREPROCESSING")

        if not preprocess_all_files():
            raise ValueError("Preprocessing failed")

        # Step 4: Transformation and semantic reports
        print("\nSTEP 3: TRANSFORMATION AND SEMANTIC REPORTS")

        if not build_curated_and_semantic():
            raise ValueError("Transformation failed")

        # Step 5: Retention
        print("\nSTEP 4: RETENTION")

        if not archive_file():
            raise ValueError("Retention failed")

        # Step 6: Final audit
        log_activity(
            "MAIN_PIPELINE",
            "SUCCESS",
            "Complete pipeline executed successfully"
        )

        print("\n========== PIPELINE SUMMARY ==========")
        print("Ingestion: COMPLETED")
        print("Preprocessing: COMPLETED")
        print("Transformation: COMPLETED")
        print("Semantic reports: COMPLETED")
        print("Retention: COMPLETED")

        print("\nPIPELINE STATUS: SUCCESS")

    except Exception as error:

        log_activity(
            "MAIN_PIPELINE",
            "FAILED",
            str(error)
        )

        print("\nPIPELINE FAILED:", error)


if __name__ == "__main__":
    run_pipeline()
