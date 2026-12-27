# Development Environment Setup

## 1. Prerequisites

- **OS:** Windows 11 Pro (64-bit) with WSL2 (`Ubuntu-24.04` recommended for Linux Celery worker execution)
- **Python:** Python 3.12 (isolated per-component virtual environments in `backend/.venv` and `ai-engine/.venv`)
- **Node.js & npm:** Node.js LTS/Current + npm
- **Git:** Git for Windows
- **Container Runtime (for isolated PostgreSQL + pgvector & Redis):** Docker Desktop with WSL2 backend (requires Administrator privileges for initial installation)

## 2. Environment Variables

1. Copy `.env.example` to `.env` at the repository root.
2. Generate strong local values for `DJANGO_SECRET_KEY`, `POSTGRES_PASSWORD`, `POSTGRES_SUPERUSER_PASSWORD`, and `REDIS_PASSWORD`.
3. Never commit `.env` to Git.

## 3. Infrastructure Services (`compose.yaml`)

Start PostgreSQL 17 (`pgvector/pgvector:pg17`), Redis (`redis:7.4-alpine`), and the Linux Celery worker:

```powershell
docker compose up -d
```

- PostgreSQL binds only to `127.0.0.1:5432` using a dedicated non-superuser role (`ats_app_user`) initialized by `database/init/01_init_pgvector.sh`.
- Redis binds only to `127.0.0.1:6379` with password authentication (`--requirepass`).

## 4. Backend Setup (`backend/`)

```powershell
.\scripts\setup.ps1
.\scripts\migrate.ps1
```

Or manually:

```powershell
cd backend
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py runserver 127.0.0.1:8000
```

## 5. Frontend Portals (`hr-portal/` and `applicant-portal/`)

PowerShell execution policy on Windows may block `npm.ps1`; run via `cmd /c "npm run dev"` or use `.\scripts\start-dev.ps1`:

- **HR Portal:** `http://localhost:5173`
- **Applicant Portal:** `http://localhost:5174`
- **Django API:** `http://localhost:8000`
- **API Docs (Swagger):** `http://localhost:8000/api/docs/`

## 6. Verification

```powershell
.\scripts\test.ps1
.\scripts\healthcheck.ps1
```
