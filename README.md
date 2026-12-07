# YASHFEEN — Unified Medical AI Agent Platform

> **Prototype only — NOT FOR CLINICAL USE.** YASHFEEN is currently an engineering foundation. It does not diagnose, triage, prescribe, recommend treatment, or replace qualified healthcare professionals.

## Current implementation

- FastAPI service with strict request/response contracts.
- Explicit orchestration and a deterministic demo agent.
- Disabled diagnostic-agent placeholder; clinical assessment is unavailable.
- Structural input validation that preserves submitted text.
- Basic circuit-breaker utility.
- Docker and Docker Compose configuration.
- Automated CI and tests for API contracts, safety boundaries, and core behavior.

## Quick start

```bash
python -m pip install -r backend/requirements.txt
python -m pip install pytest httpx ruff
uvicorn backend.app.main:app --reload
```

API:
- `GET /api/v1/health`
- `GET /api/v1/safety`
- `POST /api/v1/agent`

Example request:

```json
{"message": "Hello"}
```

Run tests:

```bash
pytest
ruff check .
```

Run with Docker:

```bash
docker compose up --build
```

## Safety and privacy

Do not submit real patient information. The prototype has no authentication, PHI detector, patient database, encryption-at-rest, or production-grade rate limiter. Request bodies are not intentionally logged or persisted.

The diagnostic agent is disabled. The demo agent does not interpret symptoms or provide clinical advice. Passing automated software tests is not evidence of clinical validity.

See [Clinical Safety](docs/CLINICAL_SAFETY.md), [Security](docs/SECURITY.md), and [Architecture](docs/ARCHITECTURE.md).

## Roadmap gates

1. Human review of this engineering foundation and CI.
2. Security and privacy architecture before handling sensitive data.
3. Clinical intended-use definition and governance before any clinical capability.
4. Evidence licensing, traceability, validation, and regulatory review before clinical deployment.
