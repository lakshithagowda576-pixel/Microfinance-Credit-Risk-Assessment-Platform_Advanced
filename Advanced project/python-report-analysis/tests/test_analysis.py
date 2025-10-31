import unittest
from src.analysis import DataAnalyzer

class TestDataAnalyzer(unittest.TestCase):

    def setUp(self):
        self.analyzer = DataAnalyzer()

    def test_perform_analysis(self):
        # Assuming we have a sample dataset for testing
        sample_data = {
            'column1': [1, 2, 3, 4, 5],
            'column2': [5, 4, 3, 2, 1]
        }
        results = self.analyzer.perform_analysis(sample_data)
        self.assertIsNotNone(results)
        self.assertIn('mean', results)
        self.assertIn('median', results)

if __name__ == '__main__':
    unittest.main()