from pathlib import Path
# Main project folder
base_path = Path(".")
# List of folders
folders = [
    "config/control_files",
    "data/ingestion",
    "data/preprocessed",
    "data/curated",
    "data/semantic",
    "data/retention/archive",
    "logs",
    "src",
    "tests"
]
# Create folders
for folder in folders:
    folder_path = base_path / folder
    folder_path.mkdir(parents=True, exist_ok=True)
print("Project folders created successfully!")
