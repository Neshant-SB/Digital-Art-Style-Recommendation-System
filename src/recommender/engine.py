import os
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import pickle

class RecommenderEngine:
    def __init__(self, style_data_path):
        self.style_data_path = style_data_path
        self.model = None

    def train_model(self):
        # Load the dataset
        data = pd.read_json(self.style_data_path)

        # Separate features (X) and target (y)
        X = data.drop(columns=["name", "target"])
        y = data["target"]

        # Split the data into training and testing sets
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

        # Train a Random Forest Classifier
        self.model = RandomForestClassifier(random_state=42)
        self.model.fit(X_train, y_train)

        # Ensure the models directory exists
        models_dir = "x:/Projects/digital-art-style-recommendations/models"
        os.makedirs(models_dir, exist_ok=True)

        # Save the trained model to a file
        model_path = os.path.join(models_dir, "recommender_model.pkl")
        with open(model_path, "wb") as f:
            pickle.dump(self.model, f)

        print("Model trained and saved successfully!")
    
    def recommend_styles(self, user_preferences):
        # Load the trained model if not already loaded
        if not self.model:
            model_path = "x:/Projects/digital-art-style-recommendations/models/recommender_model.pkl"
            with open(model_path, "rb") as f:
                self.model = pickle.load(f)

        # Load the dataset
        data = pd.read_json(self.style_data_path)

        # Prepare the feature matrix (X) for all styles
        X = data.drop(columns=["name", "target"])

        # Predict relevance for all styles
        predictions = self.model.predict(X)

        # Filter and prioritize styles based on predictions and user preferences
        recommended_styles = []
        for i, row in X.iterrows():
            if predictions[i] == 1:  # Check if the model predicts relevance
                # Count the number of matching attributes
                match_count = sum(row[attr] == 1 and user_preferences.get(attr, 0) == 1 for attr in user_preferences)
                if match_count > 0:  # Only include styles with at least one matching attribute
                    recommended_styles.append((data.loc[i, "name"], match_count))

        # Sort styles by the number of matching attributes (descending order)
        recommended_styles.sort(key=lambda x: x[1], reverse=True)

        # Return only the top 5 styles
        return [style[0] for style in recommended_styles[:5]]