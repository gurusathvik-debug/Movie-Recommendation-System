from src.loader import merged_movies, indices, cosine_sim


def get_similar_movies(movie_title, top_n=10):
    """
    Returns movies similar to the given movie using cosine similarity.
    """

    if movie_title not in indices:
        return None

    idx = indices[movie_title]

    similarity_scores = list(enumerate(cosine_sim[idx]))

    similarity_scores = sorted(
        similarity_scores,
        key=lambda x: x[1],
        reverse=True
    )

    similarity_scores = similarity_scores[1:top_n + 1]

    movie_indices = [i[0] for i in similarity_scores]

    recommendations = merged_movies.iloc[movie_indices][
        ["movieId", "title", "genres", "director"]
    ].copy()

    recommendations["Similarity"] = [
        score[1] for score in similarity_scores
    ]

    return recommendations.reset_index(drop=True)
