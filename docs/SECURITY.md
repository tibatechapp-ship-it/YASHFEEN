# Security model and limitations

## Current controls

- Strict Pydantic request contracts reject unknown fields.
- Request text is bounded to 2,000 characters.
- The security kernel preserves submitted text; it does not rewrite clinical language.
- The application does not log request bodies or persist submitted messages.
- The diagnostic agent is disabled and cannot be invoked through the public API.
- The container runs as a non-root user with a read-only root filesystem and dropped Linux capabilities.

## Explicit limitations

- No authentication or authorization is implemented.
- No distributed rate limiter is implemented; do not expose this prototype publicly.
- No PHI/PII detector is claimed. Do not submit real patient data.
- No LLM is connected, so prompt-injection defenses are not represented as solved.
- No database, encryption-at-rest, secrets manager, or audit store is included.
- The in-process circuit breaker is a utility only; it is not a distributed resilience mechanism.

Before any real deployment, require threat modelling, authentication, authorization, secret management,
privacy review, security testing, monitoring, incident response, and jurisdiction-specific compliance.
