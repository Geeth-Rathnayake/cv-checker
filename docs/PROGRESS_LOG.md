# Project Progress Log

## Phase 01 — Project Foundation and Development Environment Setup

### 2026-12-15 — Initial Environment Inspection & Scaffolding
- Inspected Windows 11 Pro workstation (AMD Ryzen 7 5700X, 16 GB RAM, Node.js v24.19.0, npm 11.17.0, Git 2.55.0, WSL2 Ubuntu-24.04).
- Installed Python 3.12.10 alongside existing Python 3.14.7.
- Created full modular directory layout (`backend/`, `hr-portal/`, `applicant-portal/`, `ai-engine/`, `database/`, `storage/`, `tests/`, `scripts/`, `deployment/`, `docs/`, `.vscode/`) and initialized local Git repository on `main`.
- Configured root files (`README.md`, `AGENTS.md`, `.gitignore`, `.editorconfig`, `.env.example`, `compose.yaml`) and generated local `.env` with strong random credentials (excluded from Git).
- Initialized Django 5.2 LTS + DRF backend with 10 modular apps, minimal custom `accounts.User` model + initial migration, Argon2 password hashing, environment-separated settings (`base.py`, `dev.py`, `prod.py`), `/api/v1/health/`, `/api/docs/`, and Celery test task (`ping_worker`).
- Initialized independent React + TypeScript + Vite + Tailwind CSS v4 frontends for `hr-portal/` (port 5173) and `applicant-portal/` (port 5174); verified Prettier, ESLint, Vitest, TypeScript, Vite production build, `npm audit` (0 vulnerabilities), and live dev servers.
- Scaffolded `ai-engine/` interfaces (`document_parser`, `text_preprocessing`, `skill_extraction`, `qualification_extraction`, `experience_extraction`, `embedding_service`, `semantic_matching`, `requirement_validation`, `evaluation`) and local model config placeholders (`BAAI/bge-base-en-v1.5`, `sentence-transformers/all-MiniLM-L6-v2`).
- Installed all 11 recommended VS Code extensions and created `.vscode/extensions.json` and `.vscode/settings.json`.

### 2026-12-27 — Relocated Workspace to `H:\CV Checker` & Completed AI Engine Environment
- Relocated project cleanly to `H:\CV Checker` (~87.8 GB free space) to avoid `C:` drive disk pressure during Python/AI package installation and future model caching.
- Recreated isolated Python 3.12 virtual environments directly on `H:\CV Checker\backend\.venv` and `H:\CV Checker\ai-engine\.venv`.
- Installed and configured PostgreSQL 16, `pgvector` (`0.6.0`), and Redis (`7.0.15`) in WSL2 (`Ubuntu-24.04`) with dedicated non-superuser role `ats_app_user` and Redis password authentication bound to `127.0.0.1`.
- Verified Django database check, initial migrations on `ats_dev`, `pgvector` extension query, live `GET /api/v1/health/` (`"database": "connected"`), and live Celery worker task execution (`ping_worker` via Redis).
- Created initial local Git commit on `main` after verifying `.env`, `.venv`, `node_modules`, and `storage/private_cvs/` exclusions.
