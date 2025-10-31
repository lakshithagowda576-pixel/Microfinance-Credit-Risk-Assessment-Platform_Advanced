import pandas as pd

def load_data(file_path):
    """
    Load a dataset from a specified file path.

    Parameters:
    file_path (str): The path to the dataset file.

    Returns:
    DataFrame: A pandas DataFrame containing the loaded data.
    """
    try:
        data = pd.read_csv(file_path)
        return data
    except Exception as e:
        print(f"Error loading data from {file_path}: {e}")
        return None