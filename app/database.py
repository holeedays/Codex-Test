import sqlite3
from pathlib import Path

from flask import Flask, g

DEFAULT_LINKS = [
    "https://www.wikipedia.org",
    "https://www.openai.com",
    "https://www.python.org",
    "https://developer.mozilla.org",
    "https://www.nasa.gov",
]


def get_db() -> sqlite3.Connection:
    if "db" not in g:
        g.db = sqlite3.connect(g.db_path)
        g.db.row_factory = sqlite3.Row
    return g.db


def close_db(_: Exception | None = None) -> None:
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db(app: Flask) -> None:
    db_path = Path(app.root_path).parent / app.config["DATABASE"]

    def _setup() -> None:
        g.db_path = str(db_path)
        db = get_db()
        db.execute(
            """
            CREATE TABLE IF NOT EXISTS websites (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                url TEXT NOT NULL UNIQUE
            )
            """
        )

        existing_count = db.execute("SELECT COUNT(*) AS count FROM websites").fetchone()["count"]
        if existing_count == 0:
            db.executemany("INSERT INTO websites(url) VALUES(?)", ((url,) for url in DEFAULT_LINKS))

        db.commit()

    @app.before_request
    def _ensure_db_path() -> None:
        g.db_path = str(db_path)

    with app.app_context():
        _setup()

    app.teardown_appcontext(close_db)
