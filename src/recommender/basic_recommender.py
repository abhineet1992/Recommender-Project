class BasicRecommender:
    def __init__(self, data):
        self.data = data

    def recommend(self, user_id, n=5):
        """Recommend top-n items for a user (dummy implementation)."""
        return self.data.sample(n=n)
