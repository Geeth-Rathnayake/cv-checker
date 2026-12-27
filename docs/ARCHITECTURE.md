# System Architecture

## Deployment Model

- **Single-Company, Single-Tenant Architecture:** Each customer company operates its own independent application stack, database instance, and private file storage. Multi-tenant SaaS patterns (shared schemas with tenant IDs) are explicitly excluded.

## Logical Components

```text
+---------------------------+        +---------------------------+
|         HR Portal         |        |     Applicant Portal      |
| React + Vite + TS (5173)  |        | React + Vite + TS (5174)  |
+-------------+-------------+        +-------------+-------------+
              |                                    |
              +-----------------+------------------+
                                | HTTPS / REST JSON
                                v
               +----------------+----------------+
               |      Central Backend API        |
               |   Django 5.2 LTS + DRF (8000)   |
               +--------+---------------+--------+
                        |               |
          Psycopg 3     |               | Redis Broker (6379)
                        v               v
      +-----------------+---+     +-----+------------------+
      | PostgreSQL + pgvector|     |     Celery Worker      |
      |       (5432)         |     |  (Linux / WSL2 / OCI)  |
      +----------------------+     +-----------+------------+
                                               |
                                               v
                                   +-----------+------------+
                                   |       AI Engine        |
                                   | Local CPU NLP & Vectors|
                                   +------------------------+
```

## Backend Modular Applications (`backend/apps/`)

- `accounts`: Custom user model and future authentication/role boundaries.
- `core`: Health-check endpoint, shared utilities, base abstractions.
- `vacancies`: Job posting lifecycle (future phase).
- `candidates`: Applicant profiles and CV metadata (future phase).
- `applications`: Application submissions and stage transitions (future phase).
- `screening`: Asynchronous AI parsing and semantic matching orchestration (future phase).
- `interviews`: Scheduling and interview scorecards (future phase).
- `notifications`: Email and in-app notifications (future phase).
- `audit`: Immutable audit trail of recruitment actions (future phase).
- `system_settings`: Single-tenant instance configuration (future phase).

## Stack Evolution Note (Academic Proposal vs. Revised Architecture)

- **Original Academic Proposal:** Laravel (PHP), MySQL, and FastAPI microservice.
- **Revised Proposed Architecture:** Python 3.12, Django 5.2 LTS + Django REST Framework, PostgreSQL with `pgvector`, Celery + Redis, and a unified Python AI worker (`ai-engine/`).
- **Rationale:** Consolidating backend and AI processing in Python eliminates cross-language serialization overhead, leverages `pgvector` for native vector similarity indexing inside PostgreSQL, and uses Django's built-in ORM, admin, and security protections.
- **[SUPERVISOR APPROVAL REQUIRED]:** Formal academic supervisor sign-off is required to ratify the transition from Laravel/MySQL/FastAPI to Django/PostgreSQL/Celery.
