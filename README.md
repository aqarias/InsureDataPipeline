
# InsureDataPipeline

## Project Overview

InsureDataPipeline is a Python-based ETL project designed to process insurance data through automated data validation, preprocessing, transformation and reporting.

## Technologies Used

- Python
- Pandas
- JSON
- CSV
- Parquet
- PyArrow
- Unit Testing

## Project Features

1. Automated source file validation.
2. JSON-based control file validation.
3. Data cleaning and duplicate removal.
4. Data preprocessing and Parquet generation.
5. Curated insurance data transformation.
6. Policy-wise KPI reporting.
7. City-wise KPI reporting.
8. Audit logging.
9. Source file archival.
10. Automated testing.

## Project Structure

```text
InsureDataPipeline/
├── config/
├── data/
├── logs/
├── src/
├── tests/
├── requirements.txt
└── README.md
```

## Installation

Clone or download the project.

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Pipeline

```bash
python src/main.py
```

## Run Automated Tests

```bash
python tests/run_all_tests.py
```

## Output Files

- Curated insurance dataset
- Curated payment dataset
- Policy-wise KPI report
- City-wise KPI report
- Audit log

## Project Status

Under development.

## Author

Python Developer / Data Engineering Portfolio Project
