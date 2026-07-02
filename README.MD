# 🎬 CineMatch AI
### Hybrid Movie Recommendation System using Machine Learning

![Python](https://img.shields.io/badge/Python-3.11-blue)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-ML-orange)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-green)
![License](https://img.shields.io/badge/License-MIT-yellow)

A **Hybrid Movie Recommendation System** that combines **Content-Based Filtering** and **Collaborative Filtering (SVD)** to provide personalized movie recommendations. This project demonstrates how multiple recommendation techniques can be integrated into a single intelligent recommendation engine.

---

# 📌 Features

- 🎬 Content-Based Recommendation using TF-IDF and Cosine Similarity
- 👥 Collaborative Filtering using Singular Value Decomposition (SVD)
- 🤝 Hybrid Recommendation System
- 📊 Modular Python Project Structure
- ⚡ Fast Recommendation Generation
- 💾 Model Persistence using Joblib

---

# 🧠 Recommendation Techniques

## 1️⃣ Content-Based Filtering

Recommends movies based on:

- Genres
- Cast
- Director
- Keywords
- Movie Overview

Technique Used:

- TF-IDF Vectorization
- Cosine Similarity

---

## 2️⃣ Collaborative Filtering

Predicts ratings using:

- User Ratings
- Matrix Factorization

Algorithm:

- Singular Value Decomposition (SVD)

Library Used:

- Scikit Surprise

---

## 3️⃣ Hybrid Recommendation

Combines

- Content Similarity Score
- Predicted User Rating

Final Score:

```
Hybrid Score = 0.4 × Similarity + 0.6 × Predicted Rating
```

---

# 📂 Project Structure

```
Movie-Recommendation-System/
│
├── datasets/
│
├── models/
│   ├── cosine_similarity.pkl
│   ├── indices.pkl
│   ├── merged_movies.pkl
│   ├── svd_model.pkl
│   └── tfidf.pkl
│
├── notebooks/
│   └── movie_reco_sys.ipynb
│
├── src/
│   ├── __init__.py
│   ├── loader.py
│   ├── content_based.py
│   ├── collaborative.py
│   └── hybrid.py
│
├── test.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

# 📊 Dataset

This project uses the **MovieLens Dataset** merged with **TMDB Movie Metadata**.

The dataset contains:

- Movie Titles
- Genres
- Cast
- Directors
- Keywords
- Overviews
- User Ratings

---

# ⚙️ Technologies Used

- Python
- Pandas
- NumPy
- Scikit-Learn
- Scikit-Surprise
- Joblib
- Jupyter Notebook

---

# 🚀 Installation

Clone the repository

```bash
git clone https://github.com/gurusathvik-debug/Movie-Recommendation-System.git
```

Move into the project

```bash
cd Movie-Recommendation-System
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the project

```bash
python test.py
```

---

# 📈 Future Improvements

- Streamlit Web Application
- Movie Posters using TMDB API
- User Authentication
- User Profiles
- Watch History
- Deep Learning Recommendation Models
- Docker Deployment
- Cloud Deployment

---

# 📚 Machine Learning Concepts Used

- Natural Language Processing
- TF-IDF Vectorization
- Cosine Similarity
- Matrix Factorization
- Singular Value Decomposition (SVD)
- Hybrid Recommendation Systems

---

# 👨‍💻 Author

**Guru Sathvik**

Aspiring AI/ML Engineer passionate about Machine Learning, Recommendation Systems, Data Science, and Artificial Intelligence.

---

# ⭐ If you like this project

Please consider giving it a ⭐ on GitHub.