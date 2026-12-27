# Project Overview

## Title

**AI-Powered Intelligent Recruitment and Applicant Tracking System (ATS)**

## Context

- **Academic Context:** HNDIT Third Year Individual Project.
- **Commercial Vision:** Designed from Phase 01 as a clean, secure, modular, maintainable foundation capable of evolving into a commercial-grade recruitment product.

## Core Objectives

1. **Streamline Single-Company Recruitment:** Manage vacancies, applications, CV screening, shortlisting, interviews, and audit logs within a dedicated single-company deployment.
2. **Strict Portal Separation:** Provide completely independent web interfaces for HR staff (`hr-portal`) and job applicants (`applicant-portal`), backed by a unified Django REST API.
3. **Local-First Intelligent CV Screening:** Parse PDF/DOCX CVs and compute semantic candidate-to-vacancy matching locally using CPU-compatible Sentence Transformers, spaCy, and `pgvector`, without paid external AI APIs.
4. **Human-in-the-Loop Governance:** AI provides transparent similarity scores, extracted evidence, and requirement checks to support human HR decisions — never automatic rejections or hires.
5. **Future Desktop Packaging:** Develop and stabilize the web platform first, with a Windows desktop EXE client for HR scheduled for a later phase.

## Phase Status

- **Current Phase:** Phase 01 — Project Foundation and Development Environment Setup.
- **Scope Boundary:** No final recruitment UI, authentication workflows, vacancy management, CV screening algorithms, or interview workflows are implemented in Phase 01.
