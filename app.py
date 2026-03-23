import pickle

df = pickle.load(open("movies.pkl", "rb"))
similarity = pickle.load(open("model.pkl", "rb"))
import requests
from flask import Flask, render_template, request
import pandas as pd

app = Flask(__name__)

# Load dataset
df = pd.read_csv("movies.csv")


def fetch_poster(movie_name):
    api_key = "fc212e1c57d52921d5c424ad6d8176b2"

    import urllib.parse

    # remove year
    movie_name = movie_name.split("(")[0].strip()

    # FIX: move "The" from end to front
    if ", The" in movie_name:
        movie_name = "The " + movie_name.replace(", The", "")
    # FIX: replace 'and' with '&'
    movie_name = movie_name.replace(" and ", " & ")
    query = urllib.parse.quote(movie_name)

    url = f"https://api.themoviedb.org/3/search/movie?api_key={api_key}&query={query}"

    response = requests.get(url)
    data = response.json()

    if "results" in data and len(data["results"]) > 0:
        poster_path = data["results"][0].get("poster_path")

        if poster_path:
            return "https://image.tmdb.org/t/p/w500" + poster_path

    return "https://via.placeholder.com/150?text=No+Image"

def recommend(movie_name):
    # remove extra spaces
    movie_name = movie_name.strip()

    # normalize titles (remove spaces + lowercase)
    df["clean_title"] = df["title"].str.strip().str.lower()

    # exact match
    movie = df[df["clean_title"] == movie_name.lower()]

    # fallback partial match
    if movie.empty:
        movie = df[df["title"].str.contains(movie_name, case=False)]

    if movie.empty:
        return [("Movie not found!", "https://via.placeholder.com/150?text=No+Image")]

    index = movie.index[0]

    scores = list(enumerate(similarity[index]))
    scores = sorted(scores, key=lambda x: x[1], reverse=True)

    recommendations = []
    for i in scores[1:6]:
        title = df.iloc[i[0]].title
        poster = fetch_poster(title)
        recommendations.append((title, poster))

    return recommendations


@app.route("/", methods=["GET", "POST"])
def home():
  recommendations = []

  top_movies = df['title'].head(10).tolist()
  top_posters = [fetch_poster(movie) for movie in top_movies]

  if request.method == "POST":
        movie = request.form["movie"]
        recommendations = recommend(movie)

  return render_template("index.html",
                       recommendations=recommendations,
                       movies=df["title"].tolist(),
                       top_movies=top_movies,
                       top_posters=top_posters)  

if __name__ == "__main__":
    app.run(debug=True)
