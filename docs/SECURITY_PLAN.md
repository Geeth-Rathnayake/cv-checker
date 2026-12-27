# Security Plan

## Threat Model & Baseline Controls

1. **Authentication & Portal Boundary Isolation**
   - Separate frontend applications (`hr-portal`, `applicant-portal`) never trust client-side routing for authorization.
   - Phase 02 will enforce explicit user-type/role checks and object-level permissions on every DRF viewset and endpoint.
   - HR endpoints and Applicant endpoints will enforce strict actor-type validation so an applicant token/session cannot access HR endpoints even if called directly.

2. **Secret & Configuration Management**
   - All secrets (`DJANGO_SECRET_KEY`, database passwords, Redis passwords) are loaded from `.env` via `django-environ` and excluded via `.gitignore`.
   - Separate `config.settings.dev` and `config.settings.prod` modules; production forces `DEBUG=False`, HTTPS cookies, HSTS, and strict `ALLOWED_HOSTS`.

3. **Password Hashing**
   - `Argon2PasswordHasher` (`argon2-cffi`) configured as the primary hasher, ahead of PBKDF2 fallbacks.

4. **Database & Broker Isolation**
   - PostgreSQL uses a dedicated non-superuser role (`ats_app_user`) with least-privilege schema grants.
   - PostgreSQL (`5432`) and Redis (`6379`) bind strictly to `127.0.0.1` or the internal Docker bridge network (`ats_internal`), with Redis authentication (`--requirepass`) enabled.

5. **CORS & CSRF Protection**
   - `django-cors-headers` restricts origins explicitly to configured portal URLs (`http://localhost:5173`, `http://localhost:5174` in development).
   - CSRF protection remains enabled across Django middleware.

6. **Private CV Storage**
   - Uploaded CVs will reside in `storage/private_cvs/` outside `STATIC_ROOT` and public `MEDIA_ROOT`.
   - Access will be mediated exclusively via authenticated, permission-checked backend download endpoints.

7. **Test Data Hygiene**
   - Only synthetic, fabricated test data is permitted in automated tests and evaluation benchmarks.
