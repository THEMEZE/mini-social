from flask import Flask, render_template, request, redirect, url_for, jsonify
import sqlite3
import os
from datetime import datetime

app = Flask(__name__)

DB_PATH = "database/chat.db"

# ---------- DATABASE ----------
def init_db():
    os.makedirs("database", exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()

    c.execute("""
    CREATE TABLE IF NOT EXISTS messages (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT NOT NULL,
        content TEXT NOT NULL,
        timestamp TEXT NOT NULL
    )
    """)

    conn.commit()
    conn.close()

init_db()

# ---------- ROUTES ----------
@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        username = request.form["username"]
        return redirect(url_for("chat", username=username))
    return render_template("index.html")


@app.route("/chat/<username>")
def chat(username):
    return render_template("chat.html", username=username)


@app.route("/send", methods=["POST"])
def send_message():
    data = request.get_json()
    username = data["username"]
    content = data["content"]

    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute(
        "INSERT INTO messages (username, content, timestamp) VALUES (?, ?, ?)",
        (username, content, datetime.now().strftime("%H:%M:%S"))
    )
    conn.commit()
    conn.close()

    return jsonify({"status": "ok"})


@app.route("/messages")
def get_messages():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT username, content, timestamp FROM messages ORDER BY id ASC")
    rows = c.fetchall()
    conn.close()

    return jsonify(rows)


if __name__ == "__main__":
    app.run(debug=True)
