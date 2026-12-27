# AGENTS.md — Workspace Engineering Guidelines

## Project Identity

- **Project:** AI-Powered Intelligent Recruitment and Applicant Tracking System (HNDIT Third Year Individual Project — Commercial-Grade Foundation)
- **Phase Status:** Phase 01 (Foundation & Development Environment Setup). Do not implement business logic, authentication workflows, or final UI beyond Phase 01 scaffolding without explicit approval.

## Architectural Guardrails

1. **Single-Tenant Only:** Every deployment serves one company with one isolated database. Never introduce multi-tenant schemas, tenant discriminators, or SaaS billing logic.
2. **Separated Portals:** `hr-portal/` (port 5173) and `applicant-portal/` (port 5174) are distinct React/Vite applications sharing the `backend/` REST API (port 8000). Never rely on frontend URL separation for authorization — all role and object-level boundaries must be enforced in Django.
3. **Local AI Only:** All NLP and embedding work in `ai-engine/` runs locally on CPU (`BAAI/bge-base-en-v1.5`, `sentence-transformers/all-MiniLM-L6-v2`, `spaCy`). Never add paid external LLM/AI API clients or cloud CV processing.
4. **Human Decision Support:** AI produces transparent matching indicators and evidence. Never implement automated candidate rejection or hiring.
5. **Approved Stack Only:** Python 3.12, Django 5.2 LTS, DRF, PostgreSQL + pgvector (psycopg 3), Celery + Redis, React + TypeScript + Vite + Tailwind CSS. Never introduce PHP, Laravel, MySQL, MongoDB, or Firebase.

## Security & Data Hygiene

- Never commit `.env`, `.env.local`, database credentials, secret keys, CV files, or real personal/applicant data.
- Never connect Django to PostgreSQL as the `postgres` superuser; always use the dedicated application role.
- Keep PostgreSQL and Redis bound to `127.0.0.1` or internal container networks only.
- Keep `storage/private_cvs/` outside public static/media roots.
