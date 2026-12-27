# Project Roadmap

## Phase 01 — Project Foundation and Development Environment Setup (Current)
- Inspect development workstation and resolve/document tooling prerequisites.
- Establish modular directory layout (`backend/`, `hr-portal/`, `applicant-portal/`, `ai-engine/`, `database/`, `storage/`, `tests/`, `scripts/`, `deployment/`, `docs/`).
- Initialize Django 5.2 LTS + DRF backend with minimal `accounts.User` model and `/api/v1/health/` endpoint.
- Initialize two independent React + TypeScript + Vite + Tailwind portals (`hr-portal` and `applicant-portal`).
- Prepare Docker Compose (`pgvector/pgvector:pg17` + `redis:7.4-alpine` + Celery worker) and `ai-engine` module interfaces.
- Complete verification suite and initial local Git commit.

## Phase 02 — Authentication, RBAC & Core Domain Schema
- Finalize academic supervisor approval on architecture & role hierarchy.
- Implement separate HR and Applicant authentication endpoints with strict backend portal isolation.
- Design and migrate core models (`vacancies`, `candidates`, `applications`, `audit`, `system_settings`).

## Phase 03 — Vacancy & Application Workflows + Private CV Storage
- Implement vacancy CRUD in HR portal and public/applicant job browsing + CV upload in Applicant portal.
- Enforce private CV storage (`storage/private_cvs/`), file validation, and authenticated file streaming.

## Phase 04 — Local AI CV Parsing & Semantic Matching
- Implement PDF/DOCX parsing, spaCy preprocessing, and skill/qualification/experience extraction in `ai-engine/`.
- Benchmark `BAAI/bge-base-en-v1.5` vs `sentence-transformers/all-MiniLM-L6-v2` on synthetic evaluation datasets.
- Wire asynchronous Celery screening pipeline storing `pgvector` embeddings and explainable match reports.

## Phase 05 — Interview Management, Notifications & Hardening
- Interview scheduling, scorecards, notifications, comprehensive audit logging, and security/performance testing.

## Phase 06 — Production Deployment & HR Windows Desktop EXE
- Ubuntu Server + Nginx deployment automation (`deployment/`).
- Package HR Windows desktop EXE application connecting to the central company backend API.
