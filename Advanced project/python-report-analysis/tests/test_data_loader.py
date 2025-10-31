import unittest
import pandas as pd
from src.data_loader import load_data

class TestDataLoader(unittest.TestCase):

    def test_load_data_valid(self):
        # Assuming there is a sample CSV file in the data/raw directory for testing
        df = load_data('data/raw/sample_data.csv')
        self.assertIsInstance(df, pd.DataFrame)
        self.assertFalse(df.empty)

    def test_load_data_invalid(self):
        with self.assertRaises(FileNotFoundError):
            load_data('data/raw/non_existent_file.csv')

if __name__ == '__main__':
    unittest.main()