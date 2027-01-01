# OOP-Base Backend

Python backend service for OOP-Base.

## Tech Stack

- Python 3.13
- FastAPI
- Pydantic
- MongoDB Atlas (database: `oopbase`)
- PyMongo async API

## Environment Variables

Copy `backend/.env.example` to `backend/.env` and fill in your local values.

## Local Development

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements-dev.txt
uvicorn app.main:app --reload
```

API docs are available at `http://localhost:8000/api/v1/docs` and the health endpoint at `http://localhost:8000/api/v1/health`.

## Tests

```bash
cd backend
pytest
```
