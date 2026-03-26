from flask import Blueprint, jsonify, render_template

from .database import get_db

main_bp = Blueprint("main", __name__)


@main_bp.get("/")
def index():
    return render_template("index.html")


@main_bp.get("/api/random-url")
def random_url():
    db = get_db()
    row = db.execute("SELECT url FROM websites ORDER BY RANDOM() LIMIT 1").fetchone()

    if row is None:
        return jsonify({"error": "No websites available."}), 404

    return jsonify({"url": row["url"]})
