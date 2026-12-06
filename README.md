# Task API – From Code to Green CI

## Project Overview

Cloud Networks and DevOps Midterm Project – Kinneret Academic College.

This project provides a containerized task management REST API using FastAPI, SQLAlchemy, PostgreSQL, Docker Compose and GitHub Actions.

The assignment was completed individually with lecturer approval using two GitHub accounts:

- Student A: Dianahbous
- Student B: Dianahbous9

## 1. Prerequisites

- Ubuntu / WSL2 or Linux
- Python 3.11 or higher
- Git
- Docker
- Docker Compose

## 2. Clone the Repository

```bash
git clone https://github.com/Dianahbous/task-api-midterm.git
cd task-api-midterm
```

## 3. Local Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
mkdir -p data
```

Run the API locally using SQLite:

```bash
unset DATABASE_URL
python -m uvicorn app.main:app --reload
```

Swagger documentation:

http://127.0.0.1:8000/docs

Health endpoint:

http://127.0.0.1:8000/health

Stop the server using Ctrl+C before starting Docker.

## 4. Automated Tests and Lint

```bash
python -m pytest -v
python -m ruff check .
```

Expected results:

- 7 tests passed.
- All checks passed.

The tests cover successful task creation, invalid input, title length validation, status updates, nonexistent tasks, health and initial task listing.

## 5. Docker Build and Run

Build the Docker image:

```bash
docker build -t task-api:local .
```

Run the container:

```bash
docker run -d --name task-api-local -p 8000:8000 task-api:local
```

Verify the container:

```bash
docker ps
curl -i http://127.0.0.1:8000/health
```

Expected response:

```json
{"status":"ok"}
```

Stop and remove the container before running Compose:

```bash
docker stop task-api-local
docker rm task-api-local
```

## 6. Docker Compose and PostgreSQL

Create a local environment file:

```bash
cp .env.example .env
```

The example credentials are intended for local development only. Never commit the .env file or real passwords.

Start the services:

```bash
docker compose up -d --build
docker compose ps
```

Expected results:

- API service is running on port 8000.
- PostgreSQL service is healthy.

Verify connectivity:

```bash
curl -i http://127.0.0.1:8000/health
curl -i http://127.0.0.1:8000/tasks
```

## 7. API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | /health | Check API liveness |
| GET | /tasks | List tasks |
| POST | /tasks | Create a task |
| PATCH | /tasks/{id} | Update task status |
| DELETE | /tasks/{id} | Delete a task |

Create a task:

```bash
curl -i -X POST http://127.0.0.1:8000/tasks \
-H "Content-Type: application/json" \
-d '{"title":"Example task"}'
```

List tasks:

```bash
curl -i http://127.0.0.1:8000/tasks
```

## 8. Volume Persistence

Create a task:

```bash
curl -i -X POST http://127.0.0.1:8000/tasks \
-H "Content-Type: application/json" \
-d '{"title":"Volume persistence test"}'
```

Verify that the task exists:

```bash
curl -i http://127.0.0.1:8000/tasks
```

Remove and recreate the containers:

```bash
docker compose down
docker compose up -d
docker compose ps
```

Verify that the task still exists:

```bash
curl -i http://127.0.0.1:8000/tasks
```

PostgreSQL data is preserved in the postgres_data named volume.

Warning: docker compose down -v removes the volume and its stored data.

## 9. Continuous Integration

GitHub Actions automatically runs on pull requests and pushes to main.

The CI workflow includes:

1. Checkout code.
2. Setup Python.
3. Install dependencies.
4. Run Ruff.
5. Run pytest.
6. Build the Docker image.

Workflow configuration: .github/workflows/ci.yml

## 10. Controlled Failure Experiments

| Experiment | Failure | Solution |
|---|---|---|
| F1 | Incorrect initial task status | Restore todo status |
| F2 | Incorrect Dockerfile instruction order | Copy requirements before installation |
| F3 | Incorrect application module in CMD | Restore app.main:app |
| F4 | Incorrect database hostname | Restore db hostname |

F1 and F2 were verified in GitHub Actions.

F3 and F4 were performed and verified locally.

## 11. Troubleshooting

| Problem | Solution |
|---|---|
| ModuleNotFoundError | Activate venv and install requirements |
| Port 8000 already in use | Stop the previous server or container |
| SQLite database file error | Ensure the data directory exists |
| Docker build failure | Check Dockerfile instruction order |
| Container startup failure | Check docker logs and CMD |
| PostgreSQL connection failure | Verify DATABASE_URL and the db service name |
| Data missing after restart | Verify the named volume and avoid down -v |

Useful commands:

```bash
docker ps -a
docker compose ps -a
docker compose logs api
docker compose logs db
```

Stop Compose services without deleting data:

```bash
docker compose down
```

## 12. Project Documentation

- [API Specification](docs/API_SPEC.md)
- [Engineering Decisions](docs/ENGINEERING_DECISIONS.md)
- [Midterm Evidence](evidence/MIDTERM_EVIDENCE.md)
- [AI Usage Log](AI_USAGE.md)
- [Evidence Screenshots](evidence/screenshots/)

## 13. Repository and Pull Requests

Repository:
https://github.com/Dianahbous/task-api-midterm

- PR #1: API tests and initial CI.
- PR #2: Dockerfile and Docker build in CI.
- PR #3: F1 failure experiment.
- PR #4: F2 failure experiment.
- PR #5: Docker Compose and PostgreSQL.

## Submission Version

Final submission tag: midterm-v2.
