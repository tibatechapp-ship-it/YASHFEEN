# YASHFEEN — Unified Medical AI Agent Platform

> **Prototype only — NOT FOR CLINICAL USE.** YASHFEEN is an engineering foundation. It does not diagnose, triage, prescribe, recommend treatment, or replace qualified healthcare professionals.

## Current implementation

- FastAPI service with strict request/response contracts.
- Explicit orchestration and a deterministic non-clinical demo agent.
- Disabled diagnostic-agent placeholder; clinical assessment is unavailable.
- Structural input validation that preserves submitted text.
- Production-mode shared API-key gate for the agent endpoint.
- Basic circuit-breaker utility.
- Docker and Docker Compose configuration.
- Automated CI and tests for API contracts, access control, safety boundaries, and core behavior.

## Quick start

```bash
python -m pip install -r backend/requirements.txt
python -m pip install pytest httpx ruff
uvicorn backend.app.main:app --reload
```

API:
- `GET /api/v1/health` — liveness only.
- `GET /api/v1/safety` — published safety boundary.
- `POST /api/v1/agent` — deterministic demo response, no medical interpretation.

Example request:

```json
{"message": "Hello"}
```

## Production-mode access gate

Set `APP_ENV=production` and provide `YASHFEEN_API_KEY` through your deployment secret manager. Use a randomly generated key with at least 32 characters. Send it as the `X-API-Key` header. The service fails closed with HTTP 503 if the production key is missing or too short, and returns HTTP 401 for missing or incorrect client keys.

This is a minimal shared-secret gate, not user identity, role-based authorization, patient consent, or a substitute for an API gateway. Do not expose this prototype to the public internet or send patient data.

## Run checks

```bash
ruff check .
pytest
docker compose config
docker compose build
```

## Safety and privacy

Do not submit real patient information. There is no PHI/PII detector, patient database, encryption-at-rest, production-grade rate limiter, user identity system, or clinical audit system. Request bodies are not intentionally logged or persisted.

The diagnostic agent is disabled. The demo agent does not interpret symptoms or provide clinical advice. Passing automated software tests is not evidence of clinical validity.

See [Project Roadmap](docs/ROADMAP.md) for the nine-phase plan, deliverables, acceptance criteria, and release gates.

See [Clinical Safety](docs/CLINICAL_SAFETY.md), [Security](docs/SECURITY.md), and [Architecture](docs/ARCHITECTURE.md).

## Release gates

1. Human review of implementation and CI evidence.
2. Independent security and privacy review before any sensitive-data processing.
3. Approved clinical intended-use definition and qualified clinical governance before any clinical capability.
4. Evidence licensing, traceability, prospective validation, and jurisdiction-specific regulatory assessment before clinical deployment.
