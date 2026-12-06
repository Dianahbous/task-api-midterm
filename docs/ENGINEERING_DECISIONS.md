# Engineering Decisions

## 1. Git and Code Review

**Goal:** Maintain stable code and controlled collaboration.

**Decision:** Use separate feature branches and pull requests with two GitHub accounts.

**Reason:** Code review helps identify problems before changes are merged into main.

**Risk:** Direct changes to main may introduce undetected errors.

**Verification:** PR #1 and PR #2 included review feedback, corrective commits, approval and merging by the other account.

**Best Practice:** Avoid self-approval and self-merge, and merge only after successful CI checks.

## 2. Automated Testing

**Goal:** Verify that the API behaves according to its specification.

**Decision:** Use pytest and FastAPI TestClient with an isolated SQLite test database.

**Reason:** Automated tests detect incorrect behavior without affecting application data.

**Risk:** Insufficient test coverage may allow defects to remain undetected.

**Verification:** Seven tests passed successfully. Experiment F1 demonstrated that changing the default task status caused a test failure.

**Best Practice:** Test successful requests, invalid input, status updates and error cases.

## 3. Continuous Integration (CI)

**Goal:** Automatically verify code changes.

**Decision:** Use GitHub Actions to install dependencies, run Ruff, execute pytest and build the Docker image.

**Reason:** CI provides consistent verification for pull requests and pushes to main.

**Risk:** Without CI, broken code may be merged into the main branch.

**Verification:** Experiments F1 and F2 produced failed CI runs. Corrective commits restored successful CI runs.

**Best Practice:** Review CI results before approving and merging changes.

## 4. Dockerfile

**Goal:** Package the application in a reproducible container.

**Decision:** Use python:3.12-slim, install dependencies before copying application code, and run Uvicorn on port 8000.

**Reason:** A slim base image reduces image size, while the instruction order improves layer caching.

**Risk:** Incorrect instruction order can cause build failures. An incorrect CMD can cause runtime failures.

**Verification:** Docker build succeeded and GET /health returned HTTP 200. Experiments F2 and F3 demonstrated build and runtime failures.

**Best Practice:** Use .dockerignore, optimize Docker layers and enable unbuffered Python logging.

## 5. Docker Compose

**Goal:** Manage the API and database together.

**Decision:** Define two services, api and db, in compose.yaml and use a database healthcheck with depends_on.

**Reason:** Compose simplifies service configuration, networking and startup order.

**Risk:** Starting the API before PostgreSQL is ready may cause connection errors.

**Verification:** Both services started successfully, PostgreSQL became healthy, and API requests succeeded.

**Best Practice:** Use service names for internal communication and healthchecks for service readiness.

## 6. PostgreSQL

**Goal:** Use a dedicated relational database for application storage.

**Decision:** Use postgres:16-alpine and connect through the DATABASE_URL environment variable.

**Reason:** PostgreSQL provides reliable relational storage and runs independently from the API container.


**Risk:** Incorrect connection settings prevent the application from accessing the database.

**Verification:** Experiment F4 reproduced a connection failure by changing the hostname from db to dbx. Restoring
