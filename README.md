# 🎬 Movie Recommendation System

## 🚀 Overview

This is a Machine Learning-based Movie Recommendation System that suggests movies similar to the one selected by the user. It uses content-based filtering with cosine similarity and displays movie posters using the TMDB API.

---

## 🔥 Features

* 🎯 Recommend similar movies based on user input
* 🧠 Uses NLP (CountVectorizer + Cosine Similarity)
* 🎬 Fetches real-time movie posters using TMDB API
* ⚡ Fast performance using precomputed similarity (pickle)
* 🌐 Interactive web app using Flask

---

## 🛠️ Tech Stack

* Python
* Pandas
* Scikit-learn
* Flask
* HTML, CSS
* TMDB API

---

## ⚙️ How It Works

1. Dataset is cleaned using `clean_data.py`
2. Features are combined into a single "tags" column
3. Text is converted into vectors using CountVectorizer
4. Cosine similarity is used to find similar movies
5. Flask app displays recommendations with posters

---

## ▶️ How to Run Locally

1. Clone the repository

```
git clone https://github.com/YOUR_USERNAME/movie-recommender-system.git
```

2. Install dependencies

```
pip install pandas scikit-learn flask requests
```

3. Run data preprocessing

```
python clean_data.py
```

4. Generate model

```
python model.py
```

5. Start the app

```
python app.py
```

6. Open in browser

```
http://127.0.0.1:5000/
```

---

## 📸 Output

* Displays recommended movies
* Shows posters with titles
* Includes Top Movies section

---

## ⚠️ Note

* `.pkl` files are not included in the repository
* Run `model.py` to generate them

---

## 💼 Author

* Jiya patel

---


