def clean_data(df):
    # Function to clean the dataset
    df = df.dropna()  # Remove missing values
    df = df.reset_index(drop=True)  # Reset index after dropping
    return df

def save_results(results, filepath):
    # Function to save results to a specified file
    with open(filepath, 'w') as f:
        f.write(results)