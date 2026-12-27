# AI-Powered Intelligent Recruitment and Applicant Tracking System

Commercial-grade, single-company, single-tenant recruitment and applicant tracking system (ATS) with local AI-assisted CV parsing and semantic candidate ranking.

## Architectural Principles

- **Single-Tenant Deployment:** Each customer company runs its own independent application instance and PostgreSQL database.
- **Dual Independent Portals:** Separate frontends for HR (`hr-portal/`) and Applicants (`applicant-portal/`), communicating with a central Django REST API (`backend/`).
- **Local-First AI:** Local NLP and embedding pipeline (`ai-engine/`) using CPU-compatible PyTorch, Sentence Transformers (`BAAI/bge-base-en-v1.5` candidate, `sentence-transformers/all-MiniLM-L6-v2` baseline), and spaCy — zero paid external AI APIs.
- **Human-in-the-Loop:** AI assists and explains ranking/matching scores; it never automatically rejects or hires candidates.

## Repository Layout

- `backend/` — Django 5.2 LTS + Django REST Framework API server and modular domain apps
- `hr-portal/` — React + TypeScript + Vite + Tailwind CSS portal for HR users
- `applicant-portal/` — React + TypeScript + Vite + Tailwind CSS portal for job applicants
- `ai-engine/` — Independent local NLP, document parsing, and semantic matching module
- `database/` — PostgreSQL + `pgvector` initialization scripts and database notes
- `storage/` — Private local file storage (`storage/private_cvs/`, gitignored)
- `tests/` — Cross-component integration and verification test assets
- `scripts/` — PowerShell and Bash scripts for setup, services, migrations, tests, and health checks
- `deployment/` — Production deployment templates (Ubuntu Server, Nginx, systemd/Docker)
- `docs/` — Project architecture, requirements, security, AI model plan, and progress documentation
- `.vscode/` — Recommended IDE extensions and workspace settings

## Development URLs

- **HR Portal:** `http://localhost:5173`
- **Applicant Portal:** `http://localhost:5174`
- **Django API:** `http://localhost:8000`
- **API Documentation (OpenAPI/Swagger):** `http://localhost:8000/api/docs/`
- **PostgreSQL (`pgvector`):** `localhost:5432`

## Quick Start

See [docs/DEVELOPMENT_SETUP.md](docs/DEVELOPMENT_SETUP.md) for prerequisite checks, environment setup, and startup commands.
