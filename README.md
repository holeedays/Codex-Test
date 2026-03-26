# Random Website Redirector (Flask)

A small hostable Flask app with a single button UI. Clicking the button calls a backend API that picks a random URL from a SQLite database and redirects the browser there.

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000

## How it works

- Frontend (`templates/index.html`) shows one button.
- Button click calls `GET /api/random-url`.
- Backend queries the `websites` table and returns one random URL.
- Browser redirects to that URL.

## Database

The SQLite file `links.db` is auto-created at first app startup. Initial URLs are seeded automatically.

To add your own:

```sql
INSERT INTO websites(url) VALUES ('https://example.com');
```

## Deploying

This repo includes a `Procfile` for platforms like Heroku/Render:

```bash
gunicorn app:app
```
