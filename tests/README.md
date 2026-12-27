# Workspace Tests

Cross-component verification tests and synthetic fixtures live here.

- **Rule:** Never place real applicant names, emails, phone numbers, or CVs in test fixtures. All test inputs must be synthetic.
- Backend Django tests live under `backend/apps/*/tests.py`.
- Frontend Vitest tests live under `hr-portal/src/*.test.tsx` and `applicant-portal/src/*.test.tsx`.
