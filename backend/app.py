from flask import Flask, render_template, request, redirect, url_for, flash, session
import sqlite3, os
from flask_cors import CORS

# after creating app:
app = Flask(__name__, template_folder="../frontend")
CORS(app)   # allow all origins during development (adjust for production)


# Point Flask to the frontend folder for templates
app = Flask(__name__, template_folder="../frontend")
app.secret_key = "secret123"

# Create database if not exists
if not os.path.exists("users.db"):
    with sqlite3.connect("users.db") as conn:
        conn.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, username TEXT, password TEXT)")
        conn.execute("INSERT INTO users (username, password) VALUES (?, ?)", ("admin", "1234"))
        conn.commit()
        print("Database created: admin / 1234")

# Home route
@app.route("/")
def index():
    return render_template("index.html")

# Login route
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        with sqlite3.connect("users.db") as conn:
            cur = conn.cursor()
            cur.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
            user = cur.fetchone()

        if user:
            session["username"] = username
            return f"<h2>Welcome, {username}! 🎉</h2>"
        else:
            flash("Invalid username or password!")

    return render_template("login.html")

if __name__ == "__main__":
    app.run(debug=True)
