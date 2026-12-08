
from pathlib import Path
from datetime import date

# Project folder
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Data folders
DATA_FOLDER = PROJECT_ROOT / "data"
INGESTION_FOLDER = DATA_FOLDER / "ingestion"
PREPROCESSED_FOLDER = DATA_FOLDER / "preprocessed"
CURATED_FOLDER = DATA_FOLDER / "curated"
SEMANTIC_FOLDER = DATA_FOLDER / "semantic"
RETENTION_FOLDER = DATA_FOLDER / "retention"
ARCHIVE_FOLDER = RETENTION_FOLDER / "archive"

# Configuration and logs
CONTROL_FOLDER = PROJECT_ROOT / "config" / "control_files"
LOG_FOLDER = PROJECT_ROOT / "logs"


def create_folders():

    folders = [
        INGESTION_FOLDER,
        PREPROCESSED_FOLDER,
        CURATED_FOLDER,
        SEMANTIC_FOLDER,
        ARCHIVE_FOLDER,
        CONTROL_FOLDER,
        LOG_FOLDER
    ]

    for folder in folders:
        folder.mkdir(parents=True, exist_ok=True)


def get_file_date(file_name):

    file_date = file_name.split("_")[-1].replace(".csv", "")

    return file_date


def today_yyyymmdd():

    return date.today().strftime("%Y%m%d")
