
import streamlit as st
import pickle
import requests
import urllib.parse  # for safe URL encoding

# Load movie data and similarity scores
movies = pickle.load(open('movies_list.pkl', 'rb'))
similarity = pickle.load(open('similarity.pkl', 'rb'))
movies_list = movies['title'].values

# Streamlit Header
st.header("🎬 Movie Recommender System")

# Movie selection dropdown
select_value = st.selectbox("Select a movie from the dropdown", movies_list)

# Function to fetch movie poster using OMDb API with your API key
def fetch_poster(movie_title):
    api_key = "750e534c"  # Your actual OMDb API key
    safe_title = urllib.parse.quote(movie_title)
    url = f"https://www.omdbapi.com/?t={safe_title}&apikey={api_key}"
    try:
        response = requests.get(url, timeout=10)
        data = response.json()
        if data.get("Response") == "True":
            return data.get("Poster")
        else:
            return "https://via.placeholder.com/300x450?text=No+Image"
    except requests.exceptions.RequestException as e:
        st.error(f"Error fetching poster for '{movie_title}': {e}")
        return "https://via.placeholder.com/300x450?text=No+Image"

# Function to recommend similar movies
def recommand(movie):
    index = movies[movies['title'] == movie].index[0]
    distances = sorted(list(enumerate(similarity[index])), reverse=True, key=lambda x: x[1])
    recommend_movies = []
    recommend_posters = []

    for i in distances[1:6]:  # Skip the selected movie itself
        movie_title = movies.iloc[i[0]].title
        recommend_movies.append(movie_title)
        recommend_posters.append(fetch_poster(movie_title))

    return recommend_movies, recommend_posters

# Display recommendations when button clicked
if st.button("Show recommend"):
    movie_names, movie_posters = recommand(select_value)
    cols = st.columns(5)
    for idx, col in enumerate(cols):
     with col:
        st.text(movie_names[idx])
        st.image(movie_posters[idx], use_container_width=True)

