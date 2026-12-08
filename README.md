# InsureDataPipeline

**An End-to-End Insurance ETL Pipeline using Python**

## Project Overview

InsureDataPipeline is a Python-based ETL (Extract, Transform, Load) project designed to process insurance data through automated ingestion, validation, preprocessing, transformation, and reporting.

The pipeline processes five raw insurance CSV files and generates structured datasets and business KPI reports.

## Technologies Used

- Python
- Pandas
- JSON
- CSV
- Parquet
- PyArrow
- Unit Testing
- Git and GitHub

## ETL Workflow

1. **Data Ingestion** – Read insurance source files.
2. **Data Validation** – Validate file names, extensions, row counts, and columns using JSON control files.
3. **Preprocessing** – Clean data, handle duplicates, and prepare datasets.
4. **Transformation** – Merge and transform insurance datasets.
5. **Curated Layer** – Generate enriched insurance datasets.
6. **Reporting** – Generate policy-wise and city-wise KPI reports.
7. **Audit Logging** – Record pipeline execution events.
8. **Data Retention** – Archive source files after successful processing.

## Project Features

- Automated source file validation.
- JSON-based control file validation.
- Data cleaning and duplicate removal.
- CSV and Parquet processing.
- Insurance data transformation and merging.
- Policy-wise KPI reporting.
- City-wise KPI reporting.
- Audit logging.
- Source file archival using ZIP.
- Automated testing and error handling.

## Project Structure

```text
InsureDataPipeline/
|
|-- config/
|   |-- control_files/
|
|-- data/
|   |-- ingestion/
|   |-- preprocessed/
|   |-- curated/
|   |-- semantic/
|   |-- reports/
|   |-- retention/
|       |-- archive/
|
|-- logs/
|
|-- src/
|   |-- utils.py
|   |-- audit_logger.py
|   |-- ingestion_manager.py
|   |-- preprocessing_engine.py
|   |-- transformation_engine.py
|   |-- retention_manager.py
|   |-- main.py
|
|-- tests/
|
|-- requirements.txt
|-- README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/aqarias/InsureDataPipeline.git
```

Navigate to the project directory:

```bash
cd InsureDataPipeline
```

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

## Expected Outputs

The pipeline generates:

- `claims_enriched.parquet` – Enriched claims dataset.
- `policy_type_kpi.csv` – Policy-wise KPI report.
- `city_kpi.csv` – City-wise KPI report.
- ZIP archive containing the five original source CSV files.
- Audit logs recording pipeline activities.

Generated data and logs are stored in their respective project directories.

## Automation

The project is designed to support automated daily execution at **10:00 PM IST** using Windows Task Scheduler.

New source CSV files must be available in the ingestion folder before each scheduled run.

## Project Status

**Working Portfolio Project**

The ETL pipeline, data validation, transformation, KPI reporting, audit logging, data archival, and automated tests have been implemented and successfully tested.

## Author

Python Developer / Data Engineering Portfolio Project

GitHub: https://github.com/aqarias/InsureDataPipeline
