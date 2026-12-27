# Architecture & Technical Decision Log

| ID | Date | Decision | Status | Supervisor Approval | Rationale |
|----|------|----------|--------|---------------------|-----------|
| DEC-001 | 2026-12-15 | Single-company, single-tenant deployment | Confirmed | N/A | Matches commercial delivery model where each client owns an isolated instance and database. |
| DEC-002 | 2026-12-15 | Replace Laravel + MySQL + FastAPI with Django 5.2 LTS + PostgreSQL (`pgvector`) + Celery | Proposed | **Required** | Eliminates PHP/Python split, provides native `pgvector` indexing, and simplifies maintenance. |
| DEC-003 | 2026-12-15 | Separate `hr-portal` and `applicant-portal` React/Vite SPAs | Confirmed | N/A | Enforces strict UX and URL isolation; backed by backend role enforcement. |
| DEC-004 | 2026-12-15 | Local CPU AI using `BAAI/bge-base-en-v1.5` vs `all-MiniLM-L6-v2` baseline | Proposed | Recommended | Zero API cost, full CV data privacy, reproducible academic benchmarking. |
| DEC-005 | 2026-12-15 | Argon2 (`argon2-cffi`) as primary Django password hasher | Confirmed | N/A | OWASP-recommended memory-hard password hashing. |
| DEC-006 | 2026-12-15 | Minimal custom `accounts.User` model (`AbstractUser`) created before initial migrations | Confirmed | N/A | Enables safe schema evolution in Phase 02 without breaking Django `auth` foreign keys. |
| DEC-007 | 2026-12-15 | Use `compose.yaml` with `pgvector/pgvector:pg17` and `redis:7.4-alpine` | Proposed | N/A | Reproducible isolated database and broker setup without affecting host services. |
