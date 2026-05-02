from flask import Flask, request, jsonify
from model import recommend

app = Flask(__name__)

@app.route("/")
def home():
    return "Recommendation API Running"

@app.route("/recommend", methods=["GET"])
def get_recommendation():
    genre = request.args.get("genre")
    recs = recommend(genre)
    return jsonify(recs)

if __name__ == "__main__":
    app.run(port=5003)