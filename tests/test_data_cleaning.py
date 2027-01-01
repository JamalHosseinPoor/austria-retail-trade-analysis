import unittest
import pandas as pd

from data_cleaning import clean_retail_data


# Test data cleaning functions
class TestDataCleaning(unittest.TestCase):

    # Create sample data for testing
    def create_sample_data(self):
        return pd.DataFrame([
            {
                "indic_bt": "NETTUR",
                "nace_r2": "G47",
                "s_adj": "SCA",
                "unit": "I21",
                "geo": "AT",
                "time": "2023-02",
                "value": "120"
            },
            {
                "indic_bt": "NETTUR",
                "nace_r2": "G47",
                "s_adj": "SCA",
                "unit": "I21",
                "geo": "AT",
                "time": "2023-01",
                "value": "100"
            },
            {
                "indic_bt": "NETTUR",
                "nace_r2": "G47",
                "s_adj": "SCA",
                "unit": "I21",
                "geo": "DE",
                "time": "2023-03",
                "value": "200"
            }
        ])

    # Check empty dataset
    def test_empty_dataframe_returns_none(self):
        df = pd.DataFrame()
        result = clean_retail_data(df)

        self.assertIsNone(result)

    # Check data filtering and sorting
    def test_filtering_and_sorting(self):
        df = self.create_sample_data()
        result = clean_retail_data(df)

        self.assertEqual(len(result), 2)
        self.assertTrue((result["geo"] == "AT").all())
        self.assertTrue(result["time"].is_monotonic_increasing)

    # Check value data type
    def test_value_is_numeric(self):
        df = self.create_sample_data()
        result = clean_retail_data(df)

        self.assertTrue(
            pd.api.types.is_numeric_dtype(result["value"])
        )


# Run tests
if __name__ == "__main__":
    unittest.main()
