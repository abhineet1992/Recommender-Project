import pandas as pd

def load_data(file_path):
    """Load dataset from a CSV file."""
    return pd.read_csv(file_path)

def preprocess_data(data):
    """Basic preprocessing: drop NA and reset index."""
    data = data.dropna()
    data = data.reset_index(drop=True)
    return data