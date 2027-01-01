# OOP-Base Backend

Dedicated Python backend directory for the OOP-Base platform.

## Planned Stack

- Python 3.13
- FastAPI
- Pydantic
- MongoDB Atlas (database name: `oopbase`)
- PyMongo asynchronous API
- JWT authentication and modern password hashing
- Isolated Python execution environment for student submissions

## Directory Structure

```text
backend/
├── app/
│   ├── api/
│   │   └── v1/
│   │       └── endpoints/
│   ├── core/
│   ├── db/
│   ├── execution/
│   ├── models/
│   ├── schemas/
│   └── services/
├── tests/
├── .env.example
└── README.md
```

## Status

Phase 1 sets up the directory structure and environment template only. Dependencies, FastAPI configuration, MongoDB Atlas connection, authentication, and business logic will be introduced starting in Phase 3 (`feature/backend-foundation`).

## Environment Variables

Copy `backend/.env.example` to `backend/.env` and fill in real values locally. Never commit `backend/.env` or real credentials.
