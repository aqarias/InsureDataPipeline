# InsureDataPipeline

**An End-to-End Insurance ETL Pipeline using Python**

## Project Overview

InsureDataPipeline is a Python-based ETL (Extract, Transform, Load) project designed to process insurance data through automated ingestion, validation, preprocessing, transformation, and reporting.

The project demonstrates how multiple insurance data sources can be processed, cleaned, validated, and transformed into structured datasets for analysis and reporting.

## Technologies Used

- Python
- Pandas
- JSON
- CSV
- Parquet
- PyArrow
- Unit Testing

## ETL Workflow


1. **Data Ingestion** - Read insurance source files.
2. **Data Validation** - Validate file names, extensions, row counts, and columns using JSON control files.
3. **Preprocessing** - Clean data, handle duplicates, and prepare datasets.
4. **Transformation** - Merge and transform insurance datasets.
5. **Curated Layer** - Generate structured insurance and payment datasets.
6. **Reporting** - Generate policy-wise and city-wise KPI reports.
7. **Audit Logging** - Record pipeline execution events.
8. **Data Retention** - Archive source files after successful processing.

## Project Structure

```text
InsureDataPipeline/
|
|-- config/
|   |-- control_files/
|
|-- data/
|   |-- ingestion/
|   |-- preprocessing/
|   |-- curated/
|   |-- retention/
|
|-- logs/
|-- src/
|-- tests/
|-- requirements.txt
|-- setup_project.py
|-- test_environment.py
|-- README.md
>>>>>>> f602757 (Improve project README documentation)

## Project Features

- Automated source file validation.
- JSON-based control file validation.
- Data cleaning and duplicate removal.
- CSV and Parquet processing.
- Insurance data transformation and merging.
- Curated insurance and payment datasets.
- Policy-wise KPI reporting.
- City-wise KPI reporting.
- Audit logging.
- Source file archival.
- Automated testing and error handling.

## Project Structure

```text
InsureDataPipeline/
│
├── config/
│   └── control_files/
│
├── data/
│   ├── ingestion/
│   ├── preprocessing/
│   ├── curated/
│   └── retention/
│
├── logs/
│
├── src/
│   ├── main.py
│   ├── read_source.py
│   ├── read_all_sources.py
│   ├── validate_source.py
│   ├── preprocessing_engine.py
│   ├── transformation_engine.py
│   ├── semantic_engine.py
│   ├── check_data_quality.py
│   ├── verify_preprocessed.py
│   ├── audit_logger.py
│   └── retention_manager.py
│
├── tests/
│
├── requirements.txt
├── setup_project.py
├── test_environment.py
└── README.md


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

- Curated insurance dataset.
- Curated payment dataset.
- Policy-wise KPI report.
- City-wise KPI report.
- Audit log.

Generated data and logs are stored in their respective project directories and are excluded from GitHub.

## Project Status

**Working Portfolio Project**

The ETL pipeline, data validation, error handling, audit logging, and automated tests have been implemented and tested.

## Author

**Python Developer / Data Engineering Portfolio Project**


GitHub: https://github.com/aqarias

