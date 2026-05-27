from flask import Flask, request, jsonify
try:
    from flask_cors import CORS
except Exception:
    # Fallback: simple CORS setup if flask_cors isn't installed
    def CORS(app):
        @app.after_request
        def _cors(response):
            response.headers.setdefault("Access-Control-Allow-Origin", "*")
            response.headers.setdefault("Access-Control-Allow-Methods", "GET,POST,PUT,DELETE,OPTIONS")
            response.headers.setdefault("Access-Control-Allow-Headers", "Content-Type,Authorization")
            return response
        return app
import json
import os

app = Flask(__name__)
CORS(app)

FILE = "students.json"


def load_students():
    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            return json.load(f)
    return []


def save_students(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)


@app.route("/students", methods=["GET"])
def get_students():
    return jsonify(load_students())


@app.route("/students", methods=["POST"])
def add_student():
    data = load_students()
    student = request.json
    data.append(student)
    save_students(data)
    return jsonify({"message": "Student added"})


@app.route("/students/<int:id>", methods=["PUT"])
def update_student(id):
    data = load_students()

    for s in data:
        if s["id"] == id:
            s["name"] = request.json["name"]
            s["marks"] = request.json["marks"]

    save_students(data)
    return jsonify({"message": "Updated"})


@app.route("/students/<int:id>", methods=["DELETE"])
def delete_student(id):
    data = load_students()
    data = [s for s in data if s["id"] != id]
    save_students(data)
    return jsonify({"message": "Deleted"})


if __name__ == "__main__":
    app.run()