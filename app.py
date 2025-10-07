
from flask import Flask, jsonify, request
from data import movies

app = Flask(__name__)

@app.route('/')
def home():
    return "🎬 Famous Movies API — Ankith (2nd Year CSE)"

@app.route('/movies', methods=['GET'])
def get_movies():
    return jsonify(movies), 200

@app.route('/movies/<int:movie_id>', methods=['GET'])
def get_movie(movie_id):
    for m in movies:
        if m['id'] == movie_id:
            return jsonify(m), 200
    return jsonify({"error": "Movie not found"}), 404

@app.route('/directors', methods=['GET'])
def get_directors():
    directors = {}
    for m in movies:
        d = m['director']
        directors.setdefault(d, []).append({"id": m["id"], "title": m["title"], "year": m["year"]})
    out = [{"director": k, "movies": v} for k, v in directors.items()]
    return jsonify(out), 200

@app.route('/search', methods=['GET'])
def search_movies():
    q = request.args.get('title', '').strip().lower()
    if not q:
        return jsonify({"error": "Query param 'title' is required"}), 400
    results = [m for m in movies if q in m['title'].lower()]
    return jsonify(results), 200

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=True)