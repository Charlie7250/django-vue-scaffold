Django + Vue Scaffold

This repo is a monorepo scaffold for building a full-stack web application using:

Django (backend API, Python 3.12+)

Django REST Framework (API layer)

Vue 3 + Vite (frontend SPA)

TailwindCSS v4 (styling)

Postgres (primary DB, optional SQLite fallback for dev)

GitHub Actions (CI for backend + frontend)

Optional Docker (for reproducible services / deployment)

It is intended as a starter kit: secure by default, dev-friendly, and production-ready with minimal tweaks.

Repository Structure:
```
portfolio-tracker/
│
├── backend/                 # Django project
│   ├── config/              # settings split into base/dev/prod
│   ├── apps/portfolio/      # example Django app
│   ├── manage.py
│   └── requirements.txt
│
├── frontend/                # Vue 3 + Vite + Tailwind
│   ├── src/
│   ├── package.json
│   ├── tailwind.config.js
│   └── vite.config.ts
│
├── .github/workflows/       # GitHub Actions CI/CD pipelines
│   ├── backend.yml
│   └── frontend.yml
│
├── .env.example             # example environment variables
├── .editorconfig            # formatting rules (Python + JS/TS)
├── .gitignore
└── README.md
```

Getting Started:


1. Clone & install dependencies

git clone <repo-url>
cd <project name>

Backend (Python)
cd backend
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt

Frontend (Node)
cd frontend
npm install


2. Environment setup

Copy .env.example → .env and adjust as needed:

DJANGO_SETTINGS_MODULE=config.settings.dev
DJANGO_SECRET_KEY=change-me
DJANGO_ALLOWED_HOSTS=localhost,127.0.0.1
# DATABASE_URL=postgres://app:app@localhost:5432/app


3. Run the backend

cd backend
python manage.py migrate
python manage.py runserver

Django will start at http://localhost:8000


4. Run the frontend
cd frontend
npm run dev

Vue will start at http://localhost:5173

It proxies API calls to Django (configure in vite.config.ts).


API proxying

During development, Vue (via Vite) proxies all requests beginning with /api/ to the Django backend (running on port 8000).
This avoids CORS issues and keeps frontend code clean.

Example request from Vue:

const res = await fetch("/api/portfolio/");


Vite intercepts /api/ and forwards to:

http://localhost:8000/api/portfolio/


The proxy configuration lives in frontend/vite.config.ts and looks like this:

```
server: {
  proxy: {
    "/api": {
      target: "http://localhost:8000",
      changeOrigin: true,
    },
  },
},
```


Scaffold Properties

Split settings:

base.py = shared defaults

dev.py = local dev (debug on, sqlite fallback)

prod.py = prod security hardening (secure cookies, HSTS, SSL redirect)

Database:

Uses DATABASE_URL env var if present (Postgres recommended).

Falls back to SQLite at backend/db.sqlite3 if unset.

Static files:

Served in dev automatically.

In prod, use collectstatic → STATIC_ROOT (backend/staticfiles/).

Frontend:

Vue 3 + Vite.

Tailwind v4 (@import "tailwindcss") with purge enabled by default.

CI/CD:

GitHub Actions runs lint + tests for backend and build for frontend.

Easily extended with Postgres service or Docker builds.

EditorConfig & Pre-commit (optional):

Consistent indentation: Python 4 spaces, JS/TS 2 spaces.

Black/Ruff/isort linting hooks available.



Commands Cheat Sheet:

# Backend
python manage.py migrate       # apply migrations
python manage.py createsuperuser
pytest                         # run tests

# Frontend
npm run dev                    # dev server
npm run build                  # production build
npm run lint                   # lint frontend

# CI
gh workflow run backend.yml    # (manual trigger example)
