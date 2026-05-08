import streamlit as st
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# ---------------- LOAD DATA ----------------
df = pd.read_csv("imdb_movies_2024.csv")

# ---------------- TF-IDF ----------------
tfidf = TfidfVectorizer()
vectors = tfidf.fit_transform(df['Cleaned_Storyline'])

# ---------------- COSINE SIMILARITY ----------------
similarity = cosine_similarity(vectors)

# ---------------- RECOMMEND FUNCTION ----------------
def recommend(movie_name):

    movie_index = df[df['Movie Name'] == movie_name].index[0]

    distances = similarity[movie_index]

    movies_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    recommended_movies = []

    for movie in movies_list:
        recommended_movies.append({
            "title": df.iloc[movie[0]]['Movie Name'],
            "story": df.iloc[movie[0]]['Storyline']
        })

    return recommended_movies

# ---------------- TITLE ----------------
st.markdown("<h1>🎬 IMDB Movie Recommendation System</h1>", unsafe_allow_html=True)

st.write("### Find movies based on storyline similarity 🍿")

# ---------------- SELECT MOVIE ----------------
movie_name = st.selectbox(
    "🎥 Choose a Movie",
    df['Movie Name'].values
)

# ---------------- BUTTON ----------------
if st.button("🚀 Recommend Movies"):

    recommendations = recommend(movie_name)

    st.success("Top 5 Recommended Movies")

    for movie in recommendations:

        st.markdown(
            f"""
            <div class="movie-card">
                <div class="movie-title">🎞️ {movie['title']}</div>
                <br>
                <div>{movie['story']}</div>
            </div>
            """,
            unsafe_allow_html=True
        )

# ---------------- SIDEBAR ----------------
st.sidebar.title("📌 About Project")

st.sidebar.info(
    """
    This project recommends movies using:

    ✅ TF-IDF Vectorization
    ✅ Cosine Similarity
    ✅ NLP Techniques
    ✅ Streamlit UI

    Developed using Python ❤️
    """
)