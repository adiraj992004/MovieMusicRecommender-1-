
from flask import Flask, render_template, request
import pandas as pd

app = Flask(__name__)

movies = pd.read_csv('movies.csv')
songs = pd.read_csv('songs.csv')

def recommend_movies(query, n=5):
    filtered = movies[movies['title'].str.contains(query, case=False, na=False)]
    if len(filtered) == 0:
        filtered = movies.sample(n)
    return filtered.head(n).to_dict(orient='records')

def recommend_songs(query, n=5):
    filtered = songs[songs['title'].str.contains(query, case=False, na=False)]
    if len(filtered) == 0:
        filtered = songs.sample(n)
    return filtered.head(n).to_dict(orient='records')

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/movies', methods=['GET', 'POST'])
def movies_page():
    query = request.form.get('query', '')
    results = recommend_movies(query)
    return render_template('movies.html', movies=results, query=query)

@app.route('/songs', methods=['GET', 'POST'])
def songs_page():
    query = request.form.get('query', '')
    results = recommend_songs(query)
    return render_template('songs.html', songs=results, query=query)

if __name__ == '__main__':
    app.run(debug=True)
