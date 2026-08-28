# AI Commerce Products API

FastAPI service for the course Products module.

## Local setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload --port 8000
```

For a quick local run without Supabase, omit `DATABASE_URL`; the service uses a local SQLite database. The startup seed creates three demo products only when the products table is empty.

## Tests

```bash
pytest -q
```

