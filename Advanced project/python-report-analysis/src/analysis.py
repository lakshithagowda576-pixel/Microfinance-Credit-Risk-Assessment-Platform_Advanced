class DataAnalyzer:
    def __init__(self, data):
        self.data = data

    def perform_analysis(self):
        # Perform statistical analysis on the dataset
        summary = self.data.describe()
        correlations = self.data.corr()
        return summary, correlations

    def analyze_specific_feature(self, feature):
        # Analyze a specific feature in the dataset
        feature_analysis = self.data[feature].describe()
        return feature_analysis

    def check_missing_values(self):
        # Check for missing values in the dataset
        missing_values = self.data.isnull().sum()
        return missing_values

    def group_analysis(self, group_by):
        # Perform analysis grouped by a specific feature
        grouped_data = self.data.groupby(group_by).mean()
        return grouped_data