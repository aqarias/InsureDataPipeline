
from pathlib import Path
import shutil

# Get project folder
project_root = Path(__file__).resolve().parent.parent

# Define folder locations
ingestion_folder = project_root / "data" / "ingestion"
archive_folder = project_root / "data" / "retention" / "archive"

# Create archive folder
archive_folder.mkdir(parents=True, exist_ok=True)


# Function to archive a processed file
def archive_file(file_name):

    source_path = ingestion_folder / file_name
    destination_path = archive_folder / file_name

    if not source_path.exists():
        print("Source file not found:", file_name)
        return False

    shutil.move(str(source_path), str(destination_path))

    print("File archived successfully:", file_name)
    return True


# Function to record archive activity
def log_retention(file_name, status):

    from audit_logger import log_activity

    log_activity(
        "RETENTION",
        status,
        "File: " + file_name
    )
