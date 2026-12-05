
from pathlib import Path
import pandas as pd

# Get project folder
project_root = Path(__file__).resolve().parent.parent

# Audit log path
audit_file = project_root / "logs" / "audit_log.csv"

print("========== AUDIT LOG TEST ==========")

# Check whether audit file exists
if audit_file.exists():

    audit_df = pd.read_csv(audit_file)

    print("Audit file exists: YES")

    # Check required columns
    required_columns = [
        "timestamp",
        "stage",
        "status",
        "message"
    ]

    for column in required_columns:
        if column in audit_df.columns:
            print(column, ": PASS")
        else:
            print(column, ": FAIL")

    print("\nTotal audit records:", len(audit_df))

    print("\nAudit log test completed")

else:
    print("Audit file not found")
