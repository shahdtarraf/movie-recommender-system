import os
import ast
import pickle
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

MOVIES_CSV = os.path.join('movie-recommender-system-tmdb-dataset-main', 'tmdb_5000_movies.csv')
CREDITS_CSV = os.path.join('movie-recommender-system-tmdb-dataset-main', 'tmdb_5000_credits.csv')


def convert(text):
    L = []
    for i in ast.literal_eval(text):
        L.append(i['name'])
    return L


def convert_top3(text):
    L = []
    counter = 0
    for i in ast.literal_eval(text):
        if counter < 3:
            L.append(i['name'])
        counter += 1
    return L


def fetch_director(text):
    L = []
    for i in ast.literal_eval(text):
        if i.get('job') == 'Director':
            L.append(i['name'])
    return L


def collapse(L):
    L1 = []
    for i in L:
        L1.append(i.replace(" ", ""))
    return L1


def main():
    if not os.path.exists(MOVIES_CSV) or not os.path.exists(CREDITS_CSV):
        raise FileNotFoundError("CSV files not found. Expected at: {} and {}".format(MOVIES_CSV, CREDITS_CSV))

    movies = pd.read_csv(MOVIES_CSV)
    credits = pd.read_csv(CREDITS_CSV)

    movies = movies.merge(credits, on='title')
    movies = movies[['movie_id', 'title', 'overview', 'genres', 'keywords', 'cast', 'crew']]
    movies.dropna(inplace=True)

    movies['genres'] = movies['genres'].apply(convert)
    movies['keywords'] = movies['keywords'].apply(convert)

    # cast: keep top 3
    movies['cast'] = movies['cast'].apply(convert)
    movies['cast'] = movies['cast'].apply(lambda x: x[0:3])

    # crew: directors only
    movies['crew'] = movies['crew'].apply(fetch_director)

    # remove spaces inside tokens
    movies['cast'] = movies['cast'].apply(collapse)
    movies['crew'] = movies['crew'].apply(collapse)
    movies['genres'] = movies['genres'].apply(collapse)
    movies['keywords'] = movies['keywords'].apply(collapse)

    # overview tokens
    movies['overview'] = movies['overview'].apply(lambda x: x.split())

    # tags
    movies['tags'] = movies['overview'] + movies['genres'] + movies['keywords'] + movies['cast'] + movies['crew']

    new = movies.drop(columns=['overview', 'genres', 'keywords', 'cast', 'crew'])
    new['tags'] = new['tags'].apply(lambda x: " ".join(x))

    cv = CountVectorizer(max_features=5000, stop_words='english')
    vector = cv.fit_transform(new['tags']).toarray()
    similarity = cosine_similarity(vector)

    os.makedirs('model', exist_ok=True)
    with open(os.path.join('model', 'movie_list.pkl'), 'wb') as f:
        pickle.dump(new, f)
    with open(os.path.join('model', 'similarity.pkl'), 'wb') as f:
        pickle.dump(similarity, f)

    print('Model files generated: model/movie_list.pkl, model/similarity.pkl')


if __name__ == '__main__':
    main()
