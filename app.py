import streamlit as st
import pandas as pd
import requests
import pickle
import time

# Load the processed data and similarity matrix
with open('movie_data.pkl', 'rb') as file:
    movies, cosine_sim = pickle.load(file)


# Function to get movie recommendations
def get_recommendations(title, cosine_sim=cosine_sim):
    idx = movies[movies['title'] == title].index[0]

    sim_scores = list(enumerate(cosine_sim[idx]))

    sim_scores = sorted(
        sim_scores,
        key=lambda x: x[1],
        reverse=True
    )

    sim_scores = sim_scores[1:11]

    movie_indices = [i[0] for i in sim_scores]

    return movies[['title', 'movie_id']].iloc[movie_indices]


# Fetch movie poster from TMDB API
def fetch_poster(movie_id):

    # Put your NEW TMDB API key here
    api_key = "2bfe64dd9327364c5da6b5e3b37ef44e"

    url = f"https://api.themoviedb.org/3/movie/{movie_id}"

    params = {
        "api_key": api_key,
        "language": "en-US"
    }

    try:
        response = requests.get(
            url,
            params=params,
            timeout=10
        )

        response.raise_for_status()

        data = response.json()

        poster_path = data.get("poster_path")

        if poster_path:
            return f"https://image.tmdb.org/t/p/w500{poster_path}"

        return None

    except requests.exceptions.RequestException as e:
        print(f"TMDB connection error: {e}")
        return None

    except Exception as e:
        print(f"Poster error: {e}")
        return None


# ---------------- STREAMLIT UI ----------------

st.title("Movie Recommendation System")

selected_movie = st.selectbox(
    "Select a movie:",
    movies['title'].values
)


if st.button("Recommend"):

    recommendations = get_recommendations(selected_movie)

    st.write("### Top 10 recommended movies:")

    # Create 2 rows × 5 columns
    for i in range(0, 10, 5):

        cols = st.columns(5)

        for col, j in zip(cols, range(i, i + 5)):

            if j < len(recommendations):

                movie_title = recommendations.iloc[j]['title']

                movie_id = recommendations.iloc[j]['movie_id']

                poster_url = fetch_poster(movie_id)

                with col:

                    if poster_url:
                        st.image(
                            poster_url,
                            width=130
                        )
                    else:
                        st.write("🎬 Poster unavailable")

                    st.write(movie_title)