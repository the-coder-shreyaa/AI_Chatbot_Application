from flask import Flask, render_template, request, jsonify
from chatbot import ChatbotEngine
import sqlite3
from datetime import datetime
import os

app = Flask(__name__)
bot = ChatbotEngine()
DB_PATH = os.path.join(os.path.dirname(__file__), "chat_history.db")

def init_db():
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_message TEXT NOT NULL,
                bot_response TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        """)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}
    message = (data.get("message") or "").strip()
    if not message:
        return jsonify({"error": "Please enter a message."}), 400
    if len(message) > 500:
        return jsonify({"error": "Please keep your message under 500 characters."}), 400

    result = bot.get_response(message)
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute(
            "INSERT INTO messages (user_message, bot_response, created_at) VALUES (?, ?, ?)",
            (message, result["response"], datetime.now().isoformat(timespec="seconds"))
        )
    return jsonify(result)

@app.route("/api/history")
def history():
    with sqlite3.connect(DB_PATH) as conn:
        rows = conn.execute(
            "SELECT user_message, bot_response, created_at FROM messages ORDER BY id DESC LIMIT 20"
        ).fetchall()
    return jsonify([
        {"user": row[0], "bot": row[1], "time": row[2]} for row in reversed(rows)
    ])

@app.route("/health")
def health():
    return jsonify({"status": "ok", "app": "AI Chatbot Application"})

init_db()

if __name__ == "__main__":
    app.run(debug=True)
