# Requirements Register

This document separates **Confirmed Requirements**, **Proposed Design Choices**, and **Pending Decisions** requiring academic supervisor or stakeholder confirmation.

## 1. Confirmed Requirements

- **Tenant Model:** Single-company, single-tenant deployment (no multi-tenant SaaS).
- **Portal Separation:** Completely separate frontend applications, login pages, and URLs for HR (`hr-portal`) and Applicants (`applicant-portal`).
- **Unified API:** Both portals communicate with the same central REST backend (`backend`).
- **Local AI Execution:** All NLP and embedding inference runs locally without paid external AI APIs or cloud CV processing.
- **Human-in-the-Loop:** AI supports human recruitment decisions; automatic rejection or hiring is prohibited.
- **Web First, Desktop Later:** Web portals are developed first; a Windows desktop EXE for HR is planned for a later phase.
- **Data Privacy:** CVs and personal data are stored privately outside public static/media roots; no real applicant data in tests.
- **Excluded Technologies:** PHP, Laravel, Composer, MySQL, MongoDB, and Firebase must not be used.

## 2. Proposed Architecture & Technology Choices

- **Backend:** Python 3.12, Django 5.2 LTS, Django REST Framework, `drf-spectacular`, `argon2-cffi`.
- **Database:** PostgreSQL 17 with `pgvector` extension via `psycopg[binary]` (Psycopg 3).
- **Async Processing:** Celery 5 with Redis broker (executed in Linux container or WSL2).
- **AI & NLP:** `sentence-transformers`, CPU PyTorch, `spaCy`, `numpy`, `scikit-learn`, `pypdf`, `python-docx`.
- **Embedding Models:** `BAAI/bge-base-en-v1.5` (candidate primary) compared against `sentence-transformers/all-MiniLM-L6-v2` (baseline).
- **Frontend:** React, TypeScript, Vite, Tailwind CSS, React Router, Axios, TanStack React Query, React Hook Form, Zod, Lucide React, ESLint, Prettier, Vitest.

## 3. Pending Decisions & Academic Approvals

- **[SUPERVISOR APPROVAL REQUIRED]:** Approve replacement of the original academic proposal stack (Laravel + MySQL + FastAPI) with Django 5.2 LTS + PostgreSQL (`pgvector`) + Python Celery AI worker.
- **[PENDING]:** Finalize detailed HR vs. Applicant role hierarchy and permission matrix prior to Phase 02 database schema design.
- **[PENDING]:** Finalize authentication token/session strategy (e.g., HttpOnly cookie sessions vs. JWT with portal-scoped claims) before Phase 02 implementation.
- **[PENDING]:** Confirm Windows desktop packaging framework for the later HR desktop phase (e.g., Tauri or Electron wrapping `hr-portal` vs. PyWebView).
- **[PENDING]:** Confirm target local development containerization setup on this workstation (Docker Desktop vs. WSL2-native PostgreSQL + Redis, given limited free space on `C:`).
