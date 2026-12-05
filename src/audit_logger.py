
from pathlib import Path
from datetime import datetime
import pandas as pd

# Get project folder
project_root = Path(__file__).resolve().parent.parent

# Define log folder
log_folder = project_root / "logs"
log_folder.mkdir(parents=True, exist_ok=True)

# Define audit log file
audit_file = log_folder / "audit_log.csv"


# Function to record pipeline activity
def log_activity(stage, status, message):

    log_entry = {
        "timestamp": datetime.now(),
        "stage": stage,
        "status": status,
        "message": message
    }

    log_df = pd.DataFrame([log_entry])

    # Add new record without deleting old records
    if audit_file.exists():
        log_df.to_csv(
            audit_file,
            mode="a",
            header=False,
            index=False
        )
    else:
        log_df.to_csv(
            audit_file,
            index=False
        )

    print("Audit activity recorded:", stage, status)


# Test the audit logger
if __name__ == "__main__":
    log_activity(
        "TEST",
        "SUCCESS",
        "Audit logger is working"
    )
