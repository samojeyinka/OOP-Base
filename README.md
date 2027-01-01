# OOP-Base

Interactive Python Object-Oriented Programming (OOP) learning and assessment platform. Students write Python implementations directly in the browser, submit solutions, and receive automated behavioural and structural evaluations across progressive OOP learning paths.

## Technology Stack

### Frontend
- React 19 + TypeScript 6
- Vite 8 + Oxlint
- Planned: Tailwind CSS, Monaco Editor, React Router, TanStack Query, Axios, React Hook Form, Zod

### Backend (planned starting Phase 3)
- Python 3.13
- FastAPI + Pydantic
- MongoDB Atlas (database name: `oopbase`) via PyMongo async API
- JWT authentication and modern password hashing
- Isolated Python execution environment for student submissions

## Project Structure

```text
OOPBASE/
├── public/
│   └── favicon.svg
├── src/
│   ├── assets/
│   ├── components/
│   │   ├── common/
│   │   └── layout/
│   ├── features/
│   ├── hooks/
│   ├── lib/
│   ├── pages/
│   ├── types/
│   ├── App.tsx
│   ├── index.css
│   └── main.tsx
├── backend/
│   ├── app/
│   │   ├── api/
│   │   │   └── v1/
│   │   │       └── endpoints/
│   │   ├── core/
│   │   ├── db/
│   │   ├── execution/
│   │   ├── models/
│   │   ├── schemas/
│   │   └── services/
│   ├── tests/
│   ├── .env.example
│   └── README.md
├── .env.example
├── .gitignore
├── .oxlintrc.json
├── index.html
├── package.json
├── package-lock.json
├── README.md
├── tsconfig.app.json
├── tsconfig.json
├── tsconfig.node.json
└── vite.config.ts
```

## Environment Variables

Copy the example files locally and populate them with real values before running connected services:

- Frontend: `.env.example` -> `.env` (`VITE_API_BASE_URL`)
- Backend: `backend/.env.example` -> `backend/.env` (`MONGODB_URI`, `MONGODB_DB_NAME=oopbase`, `JWT_SECRET_KEY`, `CORS_ORIGINS`, etc.)

Never commit `.env` files or credentials.

## Local Frontend Setup

Prerequisites: Node.js 20+ and npm 10+.

```bash
npm install
npm run dev
```

Checks:

```bash
npm run lint
npm run build
```

## Backend Setup

Backend dependencies and application code will be added starting in Phase 3 (`feature/backend-foundation`). See [backend/README.md](backend/README.md) for the directory layout.
