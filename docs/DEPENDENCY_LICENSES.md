# Dependency Licenses Register

All proposed and installed dependencies use OSI-approved open-source or permissive licenses compatible with future commercial distribution (no GPL-only copyleft lock-in in core runtime libraries; review any transitive GPL packages before commercial distribution).

## Backend (Python)

| Package | Purpose | License |
|---------|---------|---------|
| Django 5.2 LTS | Web framework & ORM | BSD-3-Clause |
| djangorestframework | REST API framework | BSD-3-Clause |
| django-cors-headers | Restricted CORS middleware | MIT |
| django-filter | QuerySet filtering | BSD-3-Clause |
| django-environ | `.env` configuration loader | MIT |
| psycopg[binary] | PostgreSQL adapter (Psycopg 3) | LGPL-3.0-or-later |
| pgvector | Vector column & distance operators | MIT |
| drf-spectacular | OpenAPI 3.0 schema & Swagger UI | BSD-3-Clause |
| celery[redis] | Distributed task queue & Redis client | BSD-3-Clause |
| argon2-cffi | Argon2 password hashing | MIT |
| pytest / pytest-django / pytest-cov | Testing & coverage | MIT / BSD-3-Clause |
| ruff | Linter & formatter | MIT |

## AI Engine (Python)

| Package / Model | Purpose | License |
|-----------------|---------|---------|
| sentence-transformers | Local bi-encoder embeddings | Apache-2.0 |
| torch (CPU) | Tensor & neural network runtime | BSD-3-Clause |
| transformers | Hugging Face transformer runtime | Apache-2.0 |
| spacy | NLP tokenization & NER scaffolding | MIT |
| numpy | Numerical arrays | BSD-3-Clause |
| scikit-learn | Similarity & ML evaluation metrics | BSD-3-Clause |
| pypdf | PDF text extraction | BSD-3-Clause |
| python-docx | DOCX text extraction | MIT |
| `BAAI/bge-base-en-v1.5` | Candidate primary embedding model | MIT |
| `sentence-transformers/all-MiniLM-L6-v2` | Baseline comparison model | Apache-2.0 |

## Frontend (`hr-portal` & `applicant-portal`)

| Package | Purpose | License |
|---------|---------|---------|
| react / react-dom | UI library | MIT |
| vite | Build tool & dev server | MIT |
| typescript | Static type checking | Apache-2.0 |
| tailwindcss / @tailwindcss/vite | Utility-first CSS | MIT |
| react-router-dom | Client-side routing | MIT |
| axios | HTTP client | MIT |
| @tanstack/react-query | Server state caching | MIT |
| react-hook-form | Form state management | MIT |
| zod | Schema validation | MIT |
| lucide-react | Icons | ISC |
| eslint / prettier / vitest | Linting, formatting, unit tests | MIT |
