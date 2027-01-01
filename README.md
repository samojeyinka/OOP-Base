# OOP-Base

Interactive Python Object-Oriented Programming (OOP) learning and assessment platform. Students write Python implementations directly in the browser, submit solutions, and receive automated evaluations across structured OOP learning paths.

## Tech Stack

### Frontend
- React 19, TypeScript, Vite
- Tailwind CSS
- React Router, TanStack Query, Axios

### Backend
- Python, FastAPI, Pydantic
- MongoDB Atlas (PyMongo async API)
- JWT authentication and password hashing
- Isolated Python code execution environment

## Environment Variables

Copy the example files locally and add your values before running connected services:

- Frontend: `.env.example` -> `.env`
- Backend: `backend/.env.example` -> `backend/.env`

Do not commit `.env` files or credentials.

## Local Development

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
