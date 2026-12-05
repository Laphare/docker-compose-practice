# DE Practice Project

A Python project for practicing data engineering fundamentals.

## Tech Stack

- Python 3.10
- PostgreSQL 18
- Docker Compose
- pytest
- Ruff

## Project Structure

```text
docker-compose-practice/
├── src/
│   └── data_pipeline/
│       ├── __init__.py
│       └── transform.py
├── tests/
│   └── test_transform.py
├── config/
├── scripts/
├── compose.yaml
├── pyproject.toml
├── .env.example
└── README.md
```

## Setup

1. Clone the repository.
2. Create a virtual environment:

   `python3 -m venv .venv`

3. Activate it:

   `source .venv/bin/activate`

4. Install dependencies:

   `python -m pip install pytest ruff`

5. Install the project:

   `python -m pip install -e .`

## Run Tests

`python -m pytest`

## Run Code Checks

`ruff check .`

## Start PostgreSQL

Create a local `.env` file based on `.env.example`, then run:

`docker compose up -d`

PostgreSQL is available at `localhost:5432`.

Use DBeaver or another PostgreSQL client to connect.