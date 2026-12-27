# Testing Plan

## Phase 01 Verification Scope

1. **Environment & Dependency Checks**
   - Verify Python 3.12 virtual environment and `pip check` integrity.
   - Run `ruff check` on Python source files.
   - Verify no banned stack packages (PHP/Laravel/MySQL/MongoDB/Firebase) exist.

2. **Django Backend Checks**
   - `python manage.py check` (Django system checks).
   - `python manage.py makemigrations --check --dry-run` (migration consistency).
   - `GET /api/v1/health/` returning `200 OK` and verifying configured services.
   - `pytest` unit test suite with `pytest-django`.

3. **Database & Vector Verification**
   - Verify PostgreSQL connectivity via dedicated `ats_app_user` (non-superuser).
   - Verify `pgvector` extension enabled (`CREATE EXTENSION IF NOT EXISTS vector`).
   - Verify synthetic vector storage and cosine/L2 similarity query operations.

4. **Background Worker Verification**
   - Verify Redis broker connectivity and Celery worker task submission, execution, and result retrieval in Linux/WSL2 or container.

5. **Frontend Verification (`hr-portal` and `applicant-portal`)**
   - `npm run lint` (ESLint)
   - `npm run test` (Vitest)
   - `npm run build` (TypeScript compilation + Vite production bundle)
   - Dev server startup verification on ports `5173` and `5174`.

6. **Security & Hygiene Checks**
   - `git status` and `git diff --cached` review to verify `.env`, secrets, and personal data are excluded.
   - Use only synthetic/fabricated test fixtures; zero real applicant CVs or PII.
