from pathlib import Path
import zipfile

from utils import INGESTION_FOLDER, ARCHIVE_FOLDER
from audit_logger import log_activity


def archive_file():

    try:
        ARCHIVE_FOLDER.mkdir(parents=True, exist_ok=True)

        source_files = list(INGESTION_FOLDER.glob("*.csv"))

        if not source_files:
            print("No CSV files found in ingestion folder.")
            return False

        file_date = source_files[0].stem.split("_")[-1]

        zip_name = f"archive_{file_date}.zip"
        zip_path = ARCHIVE_FOLDER / zip_name
        temp_zip_path = ARCHIVE_FOLDER / f"temp_{zip_name}"

        # Create a temporary ZIP file
        with zipfile.ZipFile(
            temp_zip_path,
            "w",
            compression=zipfile.ZIP_DEFLATED
        ) as archive:

            for file_path in source_files:
                archive.write(file_path, arcname=file_path.name)

        # Verify ZIP contents
        with zipfile.ZipFile(temp_zip_path, "r") as archive:

            archived_files = archive.namelist()

            if len(archived_files) != len(source_files):
                raise ValueError("Archive verification failed")

            if not archive.testzip() is None:
                raise ValueError("ZIP file is corrupted")

        # Replace old archive only after verification
        temp_zip_path.replace(zip_path)

        # Delete original CSV files
        for file_path in source_files:
            file_path.unlink()

        print("Archive created successfully:", zip_name)
        print("Files archived:", len(archived_files))

        log_activity(
            "RETENTION",
            "SUCCESS",
            zip_name + " created successfully"
        )

        return True

    except Exception as error:

        print("Retention FAILED:", error)

        log_activity(
            "RETENTION",
            "FAILED",
            str(error)
        )

        return False

def restore_source_files():

    try:
        INGESTION_FOLDER.mkdir(parents=True, exist_ok=True)

        # Check whether CSV files already exist
        if list(INGESTION_FOLDER.glob("*.csv")):
            print("Source CSV files already available.")
            return True

        # Find the existing archive
        zip_path = ARCHIVE_FOLDER / "archive_20251017.zip"

        if not zip_path.exists():
            raise FileNotFoundError("Source archive not found")

        # Restore CSV files
        with zipfile.ZipFile(zip_path, "r") as archive:

            for file_name in archive.namelist():

                if Path(file_name).name == file_name and file_name.endswith(".csv"):

                    with archive.open(file_name) as source:
                        with open(INGESTION_FOLDER / file_name, "wb") as target:
                            target.write(source.read())

        print("Source CSV files restored successfully.")
        return True

    except Exception as error:

        print("Restore FAILED:", error)
        return False


if __name__ == "__main__":

    if archive_file():
        print("\nRetention completed successfully!")
    else:
        print("\nRetention was not completed.")
        raise SystemExit(1)
