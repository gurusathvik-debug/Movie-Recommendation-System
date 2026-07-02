import joblib
import os

# Base directory of the project
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Path to models folder
MODEL_PATH = os.path.join(BASE_DIR, "models")

# Load models
svd_model = joblib.load(os.path.join(MODEL_PATH, "svd_model.pkl"))
tfidf = joblib.load(os.path.join(MODEL_PATH, "tfidf.pkl"))
cosine_sim = joblib.load(os.path.join(MODEL_PATH, "cosine_similarity.pkl"))
merged_movies = joblib.load(os.path.join(MODEL_PATH, "merged_movies.pkl"))
indices = joblib.load(os.path.join(MODEL_PATH, "indices.pkl"))

print("✅ All models loaded successfully!")