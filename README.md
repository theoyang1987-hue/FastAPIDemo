# AI Commerce Products API

FastAPI backend for the AI Commerce Products module. It replaces the original FastAPI demo endpoints while preserving the repository's Docker and AWS ECS deployment structure.

## API

| Method | Path | Description |
| --- | --- | --- |
| GET | `/` | Service status; compatible with the existing ALB health check |
| GET | `/health` | Explicit health endpoint |
| GET | `/products` | Product catalog |
| GET | `/products/{product_id}` | Product detail with variants |

Interactive API documentation is available at `/docs` while the service is running.

## Local setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload --port 8000
```

Without `DATABASE_URL`, the service uses local SQLite. For Supabase PostgreSQL, set `DATABASE_URL` to a `postgresql+psycopg://` connection string. Startup creates three seed products only when the products table is empty.

## Tests

```bash
pytest -q
```

## Docker

```bash
docker build -t ai-commerce-api .
docker run --rm -p 8080:8080 ai-commerce-api
curl http://localhost:8080/health
```

## Existing GitHub deployment

The existing `.github/workflows/deploy-ecs.yml` and CloudFormation template are retained. The workflow listens only to pushes on `main`; pushing the feature branch does not create or update AWS resources.

Before merging to `main`, configure the repository's `AWS_ROLE_ARN` secret and provide `DATABASE_URL` securely through the runtime environment. Never commit the database URL or credentials.

