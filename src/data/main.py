import json
from src.recommender.engine import RecommenderEngine

def main():
    print("Welcome to the Digital Art Style Recommendations!")
    print("""["abstract", "vibrant", "modern", "minimalist", "colorful", "complexity", "texture_rich", "emotional_intensity", "genre_fusion", "digital_native"]""")
    user_preferences = input("Please enter your art preferences (comma-separated): ")

    # Convert user input into a dictionary of preferences
    attributes = ["abstract", "vibrant", "modern", "minimalist", "colorful", "complexity", "texture_rich", "emotional_intensity", "genre_fusion", "digital_native"]
    preferences = {attr: (1 if attr in user_preferences.lower() else 0) for attr in attributes}

    # Initialize the recommender engine
    recommender_engine = RecommenderEngine("src/data/style_data.json")

    # Train the model (only needed once)
    recommender_engine.train_model()

    # Get recommendations
    recommendations = recommender_engine.recommend_styles(preferences)

    # Display recommendations
    print("Recommended art styles:", recommendations)

if __name__ == "__main__":
    main()