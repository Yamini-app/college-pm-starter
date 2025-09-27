
# College Project Management — Starter (FastAPI + PostgreSQL)

This is a **ready-to-run backend starter** for your College Project Management app.
We'll iterate step-by-step. For now, you can bring up the API and database with Docker.

## 0) Verify prerequisites (Windows 11)

Open **PowerShell** and run:
```powershell
git --version
docker --version
docker compose version
code --version
node --version
python --version
```

If any command fails, install via **winget** (example):
```powershell
winget install Git.Git
winget install Microsoft.VisualStudioCode
winget install OpenJS.NodeJS.LTS
winget install Docker.DockerDesktop
winget install Python.Python.3.12
```

> You don't need local PostgreSQL; Docker will run it for you.

---

## 1) Run the stack

From the project root:
```powershell
docker compose up --build
```

- API: http://localhost:8000 (Docs: http://localhost:8000/docs)
- DB: PostgreSQL 16 on `localhost:5432` (inside Docker network it's `db:5432`)

You should see a `{"status":"ok"}` at:  
`http://localhost:8000/health`

Stop the stack with **Ctrl + C**, then:
```powershell
docker compose down
```

---

## 2) What’s included now

- **/backend** — FastAPI app
  - Health endpoint (`/health`)
  - CORS enabled
  - SQLAlchemy engine wired to Postgres (tables will be auto-created when we add models)
- **PostgreSQL** — runs in Docker
- **Hot reload** — code changes in `backend/app` auto-reload the API

---

## 3) Next steps we’ll do together

1. Add **User/Project/Task** models and migrations.
2. Build **Auth (JWT)**: register/login, roles (student/faculty).
3. CRUD APIs for **Projects, Tasks, Comments**.
4. Add minimal **React** frontend later.
5. Dockerize frontend and wire everything in `docker-compose.yml`.

---

## Common commands

```powershell
# Start
docker compose up --build

# Stop & remove containers
docker compose down

# Check logs
docker compose logs -f backend
docker compose logs -f db
```

