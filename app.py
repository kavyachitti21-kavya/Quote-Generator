from flask import Flask, render_template, jsonify
import sqlite3
import requests

app = Flask(__name__)


def create_database():
    conn = sqlite3.connect("quotes.db")

    conn.execute("""
        CREATE TABLE IF NOT EXISTS quotes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            text TEXT UNIQUE,
            author TEXT,
            fetched_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()


def get_random_quote():
    try:
        response = requests.get(
            "https://dummyjson.com/quotes/random",
            timeout=10
        )

        response.raise_for_status()
        data = response.json()

        return data["quote"], data["author"]

    except (requests.RequestException, KeyError, ValueError):
        return None, None


def save_quote(quote, author):
    conn = sqlite3.connect("quotes.db")

    try:
        conn.execute(
            "INSERT OR IGNORE INTO quotes (text, author) VALUES (?, ?)",
            (quote, author)
        )
        conn.commit()
    finally:
        conn.close()


def get_quote_history():
    conn = sqlite3.connect("quotes.db")
    conn.row_factory = sqlite3.Row

    quotes = conn.execute(
        "SELECT * FROM quotes ORDER BY fetched_at DESC, id DESC LIMIT 10"
    ).fetchall()

    conn.close()
    return quotes


@app.route("/")
def home():
    history = get_quote_history()
    return render_template("index.html", history=history)


@app.route("/generate")
def generate():
    quote, author = get_random_quote()

    if quote is None:
        return jsonify({
            "error": "Unable to fetch a quote. Please try again!"
        }), 503

    save_quote(quote, author)

    return jsonify({
        "quote": quote,
        "author": author
    })


@app.route("/history")
def history():
    quotes = get_quote_history()
    return jsonify([dict(item) for item in quotes])


create_database()

if __name__ == "__main__":
    app.run(debug=True)