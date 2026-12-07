# YASHFEEN Threat Model — Initial Design

**Status:** Draft design baseline; not an independent security assessment.
**Scope:** Current FastAPI prototype and planned identity/privacy foundations.
**Data rule:** No real patient data, credentials, or production secrets may be used in development or testing.

## 1. System boundary

Current components:
- FastAPI HTTP service and versioned API.
- Pydantic request/response validation.
- Security kernel and orchestrator.
- Deterministic non-clinical demo agent.
- Disabled diagnostic-agent placeholder.
- Docker runtime and GitHub Actions CI.

Not currently present:
- User identity provider, patient records, database, model provider, medical retrieval, clinical audit store, or production deployment.

## 2. Assets to protect

1. Authentication credentials, API keys, signing keys, and deployment secrets.
2. User identity and account metadata (future).
3. Health information and patient-linked records (future; prohibited until approval).
4. Authorization policies and privileged administrative operations.
5. Audit records and security telemetry.
6. Source code, build artifacts, dependencies, and deployment configuration.
7. Availability and integrity of the service.

## 3. Trust boundaries

- Internet/client to API edge.
- API route to application services.
- Application services to identity provider (future).
- Application services to database (future).
- Application services to model/retrieval providers (future).
- CI runners and artifact storage to deployment environment.
- Administrators/operators to production control plane.

Every future boundary requires explicit authentication, authorization, input validation, transport protection, and safe failure behavior.

## 4. Threat scenarios and required controls

| Threat | Example | Required controls / evidence |
|---|---|---|
| Credential theft | Leaked API key or session token | Secret manager, rotation, short-lived sessions, revocation tests |
| Broken access control | User reads another user's record | Server-side ownership checks, deny-by-default, IDOR tests |
| Privilege escalation | Patient invokes staff/admin operation | RBAC, privileged-action tests, separation of duties |
| Injection | Untrusted input reaches query or tool | Parameterized APIs, schema validation, output encoding, adversarial tests |
| Sensitive data exposure | Health text appears in logs/errors | Redaction, allowlisted telemetry, log inspection tests |
| Account takeover | Weak recovery or session handling | MFA policy where appropriate, secure recovery, session revocation |
| Supply-chain compromise | Malicious dependency or build artifact | Dependency pinning/updates, audit, provenance, protected CI |
| Denial of service | Request flood or oversized payload | Edge rate limits, quotas, timeouts, bounded parsing, load tests |
| Prompt injection (future) | Retrieved content attempts to control an agent | Treat retrieved text as data, tool allowlists, isolation, adversarial evaluation |
| Insider misuse | Privileged operator accesses records | Least privilege, audited access, review, access recertification |
| Backup exposure | Unencrypted backup copied elsewhere | Encryption, separate access, retention and restore tests |
| Misconfiguration | Public database or permissive CORS | IaC/config review, secure defaults, deployment checks |

## 5. Current controls and gaps

Implemented in the prototype: strict request contracts, bounded message length, privacy-conscious validation errors, security response headers, production shared-key gate on the agent route, and hardened container defaults.

Known gaps: shared API key is not user identity; no RBAC, sessions, database, PHI detector, encryption-at-rest, distributed rate limiter, secret manager, audit store, model integration, or production monitoring.

## 6. Risk treatment rules

- Do not accept or persist real health data until the data protection and identity gates are approved.
- Fail closed on missing or invalid security configuration.
- Do not rely on frontend-only authorization.
- Do not put message bodies, tokens, or secrets in logs.
- Keep the diagnostic agent disabled.
- Record residual risks with owner, severity, treatment, and review date.

## 7. Required validation before sensitive-data processing

- Reviewed architecture and data-flow diagrams.
- Independent threat-model review.
- Authentication, authorization, session, and IDOR tests.
- Secret scanning and dependency/container review.
- Logging and error-response inspection.
- Backup/restore and incident-response exercises.
- Privacy and jurisdiction-specific legal review.

## 8. Open decisions

- Identity provider and supported authentication methods.
- Hosting region and data residency requirements.
- Data controller/processor roles and lawful processing basis.
- Encryption/key-management service.
- Audit storage, integrity, and retention model.
- Applicable Saudi and other jurisdictional requirements.

These decisions require accountable project owners and qualified security/privacy/legal input; this document does not claim compliance.
