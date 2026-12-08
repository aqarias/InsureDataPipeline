
from pathlib import Path
import unittest
import pandas as pd
import zipfile

project_root = Path(__file__).resolve().parent.parent

curated_folder = project_root / "data" / "curated"
semantic_folder = project_root / "data" / "semantic"
archive_folder = project_root / "data" / "retention" / "archive"


class TestInsurancePipeline(unittest.TestCase):

    def test_curated_file_exists(self):
        file_path = curated_folder / "curated_insurance_data.parquet"
        self.assertTrue(file_path.exists())

    def test_curated_row_count(self):
        df = pd.read_parquet(
            curated_folder / "curated_insurance_data.parquet"
        )
        self.assertEqual(len(df), 182)

    def test_curated_missing_values(self):
        df = pd.read_parquet(
            curated_folder / "curated_insurance_data.parquet"
        )
        self.assertEqual(df.isnull().sum().sum(), 0)

    def test_curated_duplicates(self):
        df = pd.read_parquet(
            curated_folder / "curated_insurance_data.parquet"
        )
        self.assertEqual(df.duplicated().sum(), 0)

    def test_policy_kpi(self):
        df = pd.read_parquet(
            semantic_folder / "policy_wise_kpi.parquet"
        )
        self.assertEqual(len(df), 5)
        self.assertEqual(df["Claims_Count"].sum(), 182)

    def test_city_kpi(self):
        df = pd.read_parquet(
            semantic_folder / "city_wise_kpi.parquet"
        )
        self.assertEqual(len(df), 10)
        self.assertEqual(df["Claims_Count"].sum(), 182)

    def test_archived_source_files(self):

        zip_path = archive_folder / "archive_20251017.zip"

        self.assertTrue(zip_path.exists())

        expected_files = {
            "agents_20251017.csv",
            "claims_20251017.csv",
            "customers_20251017.csv",
            "payments_20251017.csv",
            "policies_20251017.csv"
        }

        with zipfile.ZipFile(zip_path, "r") as archive:
            actual_files = set(archive.namelist())

        self.assertEqual(actual_files, expected_files)

    def test_claims_enriched_row_count(self):

        file_path = curated_folder / "claims_enriched.parquet"

        self.assertTrue(file_path.exists())

        df = pd.read_parquet(file_path)

        self.assertEqual(len(df), 273)
        self.assertEqual(df["Claim_ID"].nunique(), 182)


if __name__ == "__main__":
    unittest.main(verbosity=2)
