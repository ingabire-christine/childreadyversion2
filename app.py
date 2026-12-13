
import os
import sqlite3
from flask import Flask, render_template, jsonify

app = Flask(__name__)

DB_PATH = os.environ.get(
    "DATABASE_PATH",
    os.path.join(os.path.dirname(__file__), "app.db"),
)


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db()
    conn.execute(
        "CREATE TABLE IF NOT EXISTS messages ("
        "id INTEGER PRIMARY KEY AUTOINCREMENT, "
        "content TEXT NOT NULL)"
    )
    count = conn.execute("SELECT COUNT(*) FROM messages").fetchone()[0]
    if count == 0:
        conn.execute(
            "INSERT INTO messages (content) VALUES (?)",
            ("hello world",),
        )
        conn.commit()
        print("Seeded messages table with 'hello world'")
    conn.close()


@app.route("/")
def index():
    conn = get_db()
    rows = conn.execute(
        "SELECT id, content FROM messages ORDER BY id"
    ).fetchall()
    conn.close()
    messages = [{"id": r["id"], "content": r["content"]} for r in rows]
    return render_template(
        "index.html",
        messages=messages,
        db_status="connected",
    )


@app.route("/health")
def health():
    try:
        conn = get_db()
        count = conn.execute(
            "SELECT COUNT(*) FROM messages"
        ).fetchone()[0]
        rows = conn.execute("SELECT content FROM messages").fetchall()
        conn.close()
        return jsonify({
            "status": "ok",
            "database": "connected",
            "table": "messages",
            "record_count": count,
            "records": [r["content"] for r in rows],
        })
    except Exception as e:
        return jsonify({
            "status": "error",
            "database": "disconnected",
            "error": str(e),
        }), 500


# Create the table and seed record when the app starts.
# This also runs on Render, where gunicorn imports this file.
init_db()


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "5000"))
    app.run(host="0.0.0.0", port=port)
