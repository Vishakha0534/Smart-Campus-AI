from flask import Flask, request, jsonify
import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash
import jwt
import datetime
from functools import wraps

app = Flask(__name__)
app.config["SECRET_KEY"] = "smartcampus_secret_key"


@app.route("/")
def home():
    return "Hello Vishakha 🚀 Your Backend is Running!"


# LOGIN API
@app.route("/login", methods=["POST"])
def login():

    data = request.get_json()
    username = data.get("username")
    password = data.get("password")

    if not username or not password:
        return jsonify({"error": "Username and password required"}), 400

    conn = sqlite3.connect("SmartCampusAI.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM users WHERE username=?", (username,))
    user = cursor.fetchone()

    conn.close()

    if user and check_password_hash(user[2], password):

        # Generate JWT token
        token = jwt.encode({
            "username": username,
            "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=2)
        }, app.config["SECRET_KEY"], algorithm="HS256")

        return jsonify({
            "message": "Login successful",
            "token": token
        })

    else:
        return jsonify({"error": "Invalid credentials"}), 401


# REGISTER API
@app.route("/register", methods=["POST"])
def register():

    data = request.get_json()
    username = data.get("username")
    password = data.get("password")

    if not username or not password:
        return jsonify({"error": "Username and password required"}), 400

    # hash password
    hashed_password = generate_password_hash(password)

    # connect database
    conn = sqlite3.connect("SmartCampusAI.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO users (username, password) VALUES (?, ?)",
        (username, hashed_password),
    )

    conn.commit()
    conn.close()

    return jsonify({"message": "User registered successfully"})


if __name__ == "__main__":
    app.run(debug=True)