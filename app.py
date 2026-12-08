
from flask import Flask, render_template, request, jsonify
import sqlite3
from datetime import datetime

app = Flask(__name__)

DATABASE = "notes.db"


# Connect to database
def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


# Create notes table
def create_table():
    conn = get_db()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            text TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()


# Home page
@app.route("/")
def home():
    return render_template("index.html")


# Save a note
@app.route("/notes", methods=["POST"])
def add_note():
    data = request.get_json(silent=True)

    if not data or not isinstance(data.get("text"), str) or not data["text"].strip():
        return jsonify({"error": "Note cannot be empty"}), 400

    note_text = data["text"].strip()
    created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    conn = get_db()
    cursor = conn.execute(
        "INSERT INTO notes (text, created_at) VALUES (?, ?)",
        (note_text, created_at)
    )
    conn.commit()

    note_id = cursor.lastrowid
    conn.close()

    return jsonify({
        "id": note_id,
        "text": note_text,
        "created_at": created_at
    }), 201


# Get all notes
@app.route("/notes", methods=["GET"])
def get_notes():
    conn = get_db()

    notes = conn.execute(
        "SELECT * FROM notes ORDER BY id DESC"
    ).fetchall()

    conn.close()

    return jsonify([dict(note) for note in notes])


if __name__ == "__main__":
    create_table()
    app.run(debug=True)
