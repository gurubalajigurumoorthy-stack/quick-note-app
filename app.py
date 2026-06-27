from flask import Flask, render_template, request, jsonify
import sqlite3

app = Flask(__name__)

def get_db():
    conn = sqlite3.connect("notes.db")
    conn.row_factory = sqlite3.Row
    return conn

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/notes", methods=["GET"])
def get_notes():
    conn = get_db()
    notes = conn.execute("SELECT * FROM notes ORDER BY id DESC").fetchall()
    conn.close()

    return jsonify([dict(note) for note in notes])

@app.route("/notes", methods=["POST"])
def add_note():
    data = request.get_json()

    conn = get_db()
    conn.execute(
        "INSERT INTO notes(content) VALUES(?)",
        (data["content"],)
    )
    conn.commit()
    conn.close()

    return jsonify({"message": "Note Saved"})

if __name__ == "__main__":
    conn = get_db()
    conn.execute("""
    CREATE TABLE IF NOT EXISTS notes(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        content TEXT NOT NULL
    )
    """)
    conn.commit()
    conn.close()

    app.run(debug=True)