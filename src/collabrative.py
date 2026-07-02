from src.loader import svd_model


def predict_rating(user_id, movie_id):
    """
    Predict a user's rating for a movie.
    """
    prediction = svd_model.predict(user_id, movie_id)
    return prediction.est
