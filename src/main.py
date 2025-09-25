# main.py

import pandas as pd
from src.data import load_data, preprocess_data
from src.recommender import Recommender

def main():
    # Load and preprocess data
    data = load_data('path/to/dataset.csv')
    processed_data = preprocess_data(data)

    # Initialize the recommender system
    recommender = Recommender()
    recommender.fit(processed_data)

    # Generate recommendations for a specific user
    user_id = 1  # Example user ID
    num_recommendations = 5
    recommendations = recommender.recommend(user_id, num_recommendations)

    print(f"Recommendations for user {user_id}: {recommendations}")

if __name__ == "__main__":
    main()