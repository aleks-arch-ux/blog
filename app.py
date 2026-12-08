from flask import Flask, jsonify, request

from pymongo import MongoClient

from datetime import datetime

current_time = datetime.now()

app = Flask(__name__)

client = MongoClient("mongodb://localhost:27017")

db = client["Blog"]

post = db["Post"]

@app.route("/upload", methods=["POST"])
def upload():
    body = request.get_json()
    data = {
    "title": body.get("title"),
    "content": body.get("content"),
    "category": body.get("category"),
    "tags": body.get("tags"),
    "createdAt": current_time,
    "updatedAt": current_time,
    }

    latest_id = post.find_one(sort=[("_id", -1)])

    data["_id"] = latest_id["_id"] + 1 if latest_id else 1

    post.insert_one(data)

    return data, 201

@app.route("/posts", methods=["GET"])
def get_posts():
    all_posts = list(post.find())
    return all_posts




if __name__ == "__main__":
    app.run(debug=True)