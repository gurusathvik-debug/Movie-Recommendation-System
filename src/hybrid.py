import pandas as pd

from src.content_based import get_similar_movies
from src.collaborative import predict_rating


def hybrid_recommend(user_id, movie_title, top_n=10):

    similar_movies = get_similar_movies(movie_title, top_n=50)

    if similar_movies is None:
        return None

    hybrid_scores = []

    for _, row in similar_movies.iterrows():

        movie_id = row["movieId"]

        similarity = row["Similarity"]

        predicted_rating = predict_rating(user_id, movie_id)

        normalized_rating = predicted_rating / 5

        hybrid_score = (
            0.4 * similarity +
            0.6 * normalized_rating
        )

        hybrid_scores.append([
            movie_id,
            row["title"],
            row["genres"],
            similarity,
            predicted_rating,
            hybrid_score
        ])

    recommendations = pd.DataFrame(
        hybrid_scores,
        columns=[
            "movieId",
            "title",
            "genres",
            "Similarity",
            "Predicted Rating",
            "Hybrid Score"
        ]
    )

    recommendations = recommendations.sort_values(
        by="Hybrid Score",
        ascending=False
    )

    return recommendations.head(top_n).reset_index(drop=True)
