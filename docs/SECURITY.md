# Security model and limitations

## Implemented controls

- Strict Pydantic request contracts reject unknown fields.
- Request text is bounded to 2,000 characters from one shared constant.
- Validation errors omit submitted values and validation context, avoiding accidental reflection of request content.
- API responses include no-store, content-type, framing, referrer, permissions, and content-security headers.
- A response request ID is generated for support correlation; request bodies are not logged.
- The security kernel preserves submitted text; it does not rewrite clinical language.
- The diagnostic agent is disabled and cannot be invoked through the public API.
- In production mode, `POST /api/v1/agent` requires a high-entropy shared key in the `X-API-Key` header. Missing, weak, or invalid server environment configuration fails closed.
- The container is configured to run as a non-root user with a read-only root filesystem, dropped Linux capabilities, localhost-only development binding, and resource limits.

## Explicit limitations

- The API-key gate is a shared-secret access barrier, not user identity, role-based authorization, patient consent, or a full API gateway.
- Health and safety metadata endpoints remain unauthenticated and contain no patient data.
- No distributed rate limiter is implemented; do not expose this prototype publicly.
- No PHI/PII detector is claimed. Do not submit real patient data.
- No LLM is connected, so prompt-injection defenses are not represented as solved.
- No database, encryption-at-rest, secrets manager, or audit store is included.
- The in-process circuit breaker is a utility only; it is not a distributed resilience mechanism.

Before any real deployment, require threat modelling, identity and authorization architecture, secret management,
privacy review, security testing, monitoring, incident response, and jurisdiction-specific compliance.
