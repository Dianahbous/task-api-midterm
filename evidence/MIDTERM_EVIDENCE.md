# Midterm Evidence – From Code to Green CI

## Project Information

- Repository: https://github.com/Dianahbous/task-api-midterm
- Student A: Dianahbous
- Student B: Dianahbous9
- Implementation dates: 04–06 December 2026
- Work completed individually using two GitHub accounts with lecturer approval.

## Evidence Summary

| Evidence | Date | Student | Result |
|---|---|---|---|
| E1 – PR and Review | 06/12/2026 | A and B | Reciprocal review, approval and merge |
| E2 – Local Tests | 04–06/12/2026 | A | 7 tests passed; Ruff passed |
| E3 – Failed CI | 06/12/2026 | A | F1 and F2 failed as expected |
| E4 – Fixed CI | 06/12/2026 | A | F1 and F2 restored to green |
| E5 – Docker | 06/12/2026 | A and B | Build, runtime failure, recovery and health |
| E6 – Compose | 06/12/2026 | A | PostgreSQL, persistence and F4 recovery |

## E1 – Pull Requests and Code Review

### Pull Request 1

- Branch: feature/api-tests
- Author: Dianahbous
- Reviewer and merger: Dianahbous9
- Contribution: API tests and initial CI workflow.
- Review feedback: Add validation for titles longer than 120 characters.
- Fix commit: 9d1798b
- Merge commit: b3d0f67
- Result: Approved and merged after successful CI.
- PR: https://github.com/Dianahbous/task-api-midterm/pull/1
- Green CI: https://github.com/Dianahbous/task-api-midterm/actions/runs/47650750837

### Pull Request 2

- Branch: feature/docker
- Author: Dianahbous9
- Reviewer and merger: Dianahbous
- Contribution: Dockerfile, .dockerignore and Docker build in CI.
- Review feedback: Enable unbuffered Python logging.
- Fix commit: f2ef199
- Merge commit: abf2bc3
- Result: Approved and merged after successful CI.
- PR: https://github.com/Dianahbous/task-api-midterm/pull/2
- Green CI: https://github.com/Dianahbous/task-api-midterm/actions/runs/47653963843

## E2 – Automated Tests and Lint

Commands:

```bash
python -m pytest -v
python -m ruff check .
```

Result: Seven tests passed and Ruff reported all checks passed.

The tests cover health, initial empty task list, task creation, invalid title, status update, nonexistent task deletion and title length validation.

## E3 and E4 – Controlled CI Failures and Recovery

### F1 – API Test Failure

- Branch: experiment/f1-test-failure
- Student: A
- Failure commit: 88fbdcd
- Fix commit: 7a6bc07
- Command: python -m pytest -v
- Failure result: 1 failed, 6 passed.
- Error: AssertionError: assert 'done' == 'todo'
- Root cause: The initial task status was intentionally changed from todo to done.
- Fix: Restored the correct default status to todo.
- Verification: Seven tests passed locally and CI returned to green.
- PR: https://github.com/Dianahbous/task-api-midterm/pull/3
- Failed run: https://github.com/Dianahbous/task-api-midterm/actions/runs/47655108335
- Successful run: https://github.com/Dianahbous/task-api-midterm/actions/runs/47655538008

### F2 – Docker Build Failure

- Branch: experiment/f2-docker-build
- Student: A
- Failure commit: f62b650
- Fix commit: 40df1c7
- Command: docker build --no-cache -t task-api:f2 .
- Failure result: Docker build failed with exit code 1.
- Error: Could not open requirements file.
- Root cause: RUN pip install was executed before COPY requirements.txt.
- Fix: Restored the correct instruction order.
- Verification: Local Docker build succeeded in 29.9 seconds and CI returned to green.
- PR: https://github.com/Dianahbous/task-api-midterm/pull/4
- Failed run: https://github.com/Dianahbous/task-api-midterm/actions/runs/47656107904
- Successful run: https://github.com/Dianahbous/task-api-midterm/actions/runs/47656503628

## E5 – Docker Build, Runtime and Health

### Successful Docker Operation

- Student: B
- Image: task-api:local
- Docker build: Successful.
- Container: task-api-local
- GET /health: HTTP 200 OK.
- Response: {"status":"ok"}

### F3 – Container Runtime Failure

- Branch: experiment/f3-runtime-failure
- Student: A
- Scope: Local experiment.
- Commands: docker build, docker run, docker ps -a and docker logs.
- Failure result: Container exited with code 3.
- Error: Could not import module "app.mainx".
- Root cause: The Dockerfile CMD referenced a nonexistent Python module.
- Fix: Restored app.main:app and rebuilt the image.
- Verification: Application startup completed and GET /health returned HTTP 200 OK.
- This experiment was performed locally, not in CI.

## E6 – Docker Compose and PostgreSQL

### Compose Configuration

- Branch: feature/compose-postgres
- Student: A
- PR: https://github.com/Dianahbous/task-api-midterm/pull/5
- Commit: a68b135
- Merge commit: 5707dfc
- Green CI: https://github.com/Dianahbous/task-api-midterm/actions/runs/47658487618

Commands:

```bash
docker compose up -d --build
docker compose ps
curl -i http://127.0.0.1:8000/health
curl -i http://127.0.0.1:8000/tasks
```

Result: API running, PostgreSQL healthy and HTTP 200 responses.

### Volume Persistence

A task named "Volume persistence test" was created successfully with HTTP 201.

The containers were removed using docker compose down without the -v option, then recreated.

The original task with ID 1 remained available after container recreation and recovery.

This confirms that PostgreSQL data persisted in the postgres_data named volume.

### F4 – Database Connection Failure

- Branch: experiment/f4-db-connection
- Student: A
- Scope: Local experiment.
- Commands: docker compose down, docker compose up -d, docker compose ps -a and docker compose logs api.
- Failure: OperationalError: failed to resolve host 'dbx'.
- Root cause: DATABASE_URL referenced dbx instead of the valid Compose service name db.
- Fix: Restored the correct hostname db and recreated the containers.
- Verification: GET /health returned HTTP 200, GET /tasks returned HTTP 200 and POST /tasks returned HTTP 201.
- This experiment was performed locally, not in CI.

Final database contents:

| ID | Title | Status |
|---|---|---|
| 1 | Volume persistence test | todo |
| 2 | F4 connection fixed | todo |

## Division of Responsibility

| Role | Branch / PR | Main contribution | Other component to explain |
|---|---|---|---|
| Student A – Dianahbous | feature/api-tests / PR 1 | API tests and CI workflow | Dockerfile and Docker build |
| Student B – Dianahbous9 | feature/docker / PR 2 | Dockerfile, .dockerignore and Docker CI | API testing and CI |
| Student A – Dianahbous | F1–F4 and Compose / PR 5 | Failure experiments, PostgreSQL and persistence | Container build and runtime |
| Student B – Dianahbous9 | PR 1 and PR 5 | Code review, approval and merge | Testing and Compose |
| Student A – Dianahbous | PR 2 | Code review, approval and merge | Docker configuration |

Both account roles were performed by the same student with lecturer approval.

## Screenshots

Supporting screenshots are stored in evidence/screenshots/ and document the results of E1–E6.
