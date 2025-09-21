from flask import Flask, render_template, request, send_file, make_response
from src.recommender.engine import RecommenderEngine
from datetime import datetime
import os

app = Flask(__name__)

# Initialize the recommender engine
recommender_engine = RecommenderEngine("src/data/style_data.json")
recommender_engine.train_model()  # Train the model once when the app starts

# Global variables to track dashboard data
recommendation_count = 0
last_user_input = "None"
previous_recommendation = []
recommendation_history = []

@app.route('/')
def home():
    global recommendation_count, last_user_input, recommendation_history, previous_recommendation
    return render_template(
        'index.html',
        recommendation_count=recommendation_count,
        last_user_input=last_user_input,
        previous_recommendation=previous_recommendation,
        recommendation_history=recommendation_history
    )

@app.route('/recommend', methods=['POST'])
def recommend():
    global recommendation_count, last_user_input, recommendation_history, previous_recommendation

    # Get user preferences from the form
    user_input = request.form.getlist('preferences')  # Use getlist to handle multiple selections
    preferences_list = user_input

    # Convert user input into a dictionary of preferences
    attributes = ["abstract", "vibrant", "modern", "minimalist", "colorful", "complexity", "texture_rich", "emotional_intensity", "genre_fusion", "digital_native"]
    preferences = {attr: (1 if attr in preferences_list else 0) for attr in attributes}

    # Get recommendations
    recommendations = recommender_engine.recommend_styles(preferences)

    # Update dashboard data
    recommendation_count += 1
    last_user_input = ', '.join(preferences_list)  # Store all selected inputs as a comma-separated string

    # Update recommendation history
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    if recommendation_history:
        previous_recommendation = recommendation_history[-1]["recommendations"]
    recommendation_history.append({
        "timestamp": timestamp,
        "input": last_user_input,
        "recommendations": recommendations
    })
    if len(recommendation_history) > 5:  # Keep only the last 5 entries
        recommendation_history.pop(0)

    # Render the results
    return render_template(
        'results.html',
        recommendations=recommendations,
        user_input=last_user_input,
        recommendation_history=recommendation_history,
        previous_recommendation=previous_recommendation
    )

@app.route('/download/<int:history_index>')
def download(history_index):
    # Generate a downloadable text file for the selected history entry
    if 0 <= history_index < len(recommendation_history):
        entry = recommendation_history[history_index]
        content = f"Timestamp: {entry['timestamp']}\nInput: {entry['input']}\nRecommendations: {', '.join(entry['recommendations'])}"
        response = make_response(content)
        response.headers["Content-Disposition"] = f"attachment; filename=recommendation_{history_index + 1}.txt"
        response.mimetype = "text/plain"
        return response
    return "Invalid history index", 404

if __name__ == '__main__':
    app.run(debug=True)