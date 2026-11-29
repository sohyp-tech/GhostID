<div align="center">

# 👻 GhostID

### A lightweight identity and profile management app

GhostID is a full-stack authentication project with a React single-page application and a FastAPI backend. It includes account registration, sign-in, session cookies, profile viewing and editing, and profile image uploads.

[![React](https://img.shields.io/badge/React-20232A?style=for-the-badge&logo=react&logoColor=61DAFB)](https://react.dev/)
[![Vite](https://img.shields.io/badge/Vite-646CFF?style=for-the-badge&logo=vite&logoColor=white)](https://vite.dev/)
[![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)

</div>

---

## Features

- User registration with profile details and an optional image upload
- Email and password sign-in
- Cookie-based session authentication
- View and edit the signed-in user's profile
- Logout and session cleanup
- FastAPI backend with interactive API documentation

## Project structure

```text
GhostID/
├── backend/              # FastAPI application and Python dependencies
│   ├── app/
│   │   ├── core/         # Settings, database, and security helpers
│   │   ├── routers/      # API endpoints
│   │   └── main.py       # FastAPI application entry point
│   └── requirements.txt
├── frontend/             # React + Vite application
│   ├── index.html
│   ├── package.json
│   ├── vite.config.js
│   └── src/
│       ├── pages/
│       ├── App.jsx
│       └── main.jsx
└── README.md
```

## Requirements

- Python 3.10 or newer
- Node.js 16 or newer and npm
- A database supported by SQLAlchemy; configure its connection URL in the backend environment

## Run locally

### 1. Start the backend

```bash
cd backend
python -m venv .venv
```

Activate the virtual environment:

```bash
# macOS / Linux
source .venv/bin/activate

# Windows PowerShell
.venv\Scripts\Activate.ps1
```

Install the Python dependencies and configure the database URL in `backend/.env` (the setting is named `db_url`):

```bash
pip install -r requirements.txt
```

Start the API from the `backend` directory:

```bash
uvicorn app.main:app --reload
```

The API is available at `http://127.0.0.1:8000`; interactive documentation is at `http://127.0.0.1:8000/docs`.

### 2. Start the frontend

In another terminal:

```bash
cd frontend
npm install
npm run dev -- --host 127.0.0.1
```

Open the local URL printed by Vite. The current frontend calls the API at `http://127.0.0.1:8000`.

## API overview

| Method | Endpoint | Purpose |
| --- | --- | --- |
| `POST` | `/auth/register` | Create an account and optionally upload a profile image |
| `POST` | `/auth/signin` | Sign in and create a session cookie |
| `GET` | `/auth/users/me` | Get the current user's profile |
| `PUT` | `/auth/edit_profile` | Update profile details |
| `DELETE` | `/auth/logout` | End the current session |

## Configuration and notes

- Set the database connection string using the `db_url` setting loaded from `.env` by the backend.
- The backend stores uploaded profile images under `backend/uploads` when run from the backend directory.
- The current frontend uses a local API URL. Update it before deploying the frontend and backend to different hosts.
- Configure CORS and secure cookie settings for your deployment environment before exposing the app publicly.

## Tech stack

**Frontend:** React, React Router, Axios, Vite, CSS  
**Backend:** Python, FastAPI, SQLAlchemy, Pydantic Settings

---

<div align="center">

Built as a learning project by [sohyp-tech](https://github.com/sohyp-tech).

</div>
