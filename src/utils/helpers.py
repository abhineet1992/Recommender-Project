def print_summary(data):
    """Print basic summary of the dataset."""
    print("Shape:", data.shape)
    print("Columns:", data.columns.tolist())
    print("Head:")
    print(data.head())