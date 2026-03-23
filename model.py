import pandas as pd
import pickle
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# load cleaned dataset
df = pd.read_csv("movies.csv")

# create vectors using TAGS
cv = CountVectorizer(max_features=5000, stop_words='english')
vectors = cv.fit_transform(df["tags"]).toarray()

# similarity matrix
similarity = cosine_similarity(vectors)

# save files
pickle.dump(df, open("movies.pkl", "wb"))
pickle.dump(similarity, open("model.pkl", "wb"))

print("✅ Model created successfully!")