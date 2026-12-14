from flask import Flask, jsonify, request

from pymongo import MongoClient

from datetime import datetime

import re

app = Flask(__name__)

client = MongoClient("mongodb://localhost:27017")

db = client["Blog"]

post = db["Post"]

@app.route("/upload", methods=["POST"])
def upload():
    body = request.get_json()
    current_time = datetime.now()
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
    search = request.args.get("search")
    
    if search:
        match = {"$regex": re.escape(search), "$options": "i"}
        searched_posts = list(post.find({"$or": [
            {"title": match},
            {"content": match},
            {"category": match},
        ]}))
        if searched_posts:
            return searched_posts, 200
        else:
            return {"error": "No posts yet"}, 404
    else:
        all_posts = list(post.find())
        if all_posts:
            return all_posts, 200
        else:
            return {"error": "No posts yet"}, 404

@app.route("/posts/<int:id>", methods=["GET"])
def get_post(id):
    one_post = post.find_one({"_id":id})
    if one_post is None:
     return {"error": "Post not found"}, 404
    return one_post, 200

@app.route("/posts/update/<int:id>", methods=["POST"])
def update_post(id):
    body = request.get_json()
    current_time = datetime.now()

    result = post.update_one(
        {"_id": id},
        {"$set": {
            "title": body.get("title"),
            "content": body.get("content"),
            "category": body.get("category"),
            "tags": body.get("tags"),
            "updatedAt": current_time,
        }}
    )

    if result.matched_count == 0:
        return {"error": "Post not found"}, 404

    return post.find_one({"_id": id}), 200

@app.route("/posts/delete/<int:id>", methods=["POST"])
def delete_post(id):

    result = post.delete_one({"_id":id})

    if result.deleted_count == 0:
        return {"error": "Post not found"}, 404

    return f"Post {id} deleted", 204

if __name__ == "__main__":
    app.run(debug=True)
