# Engineering Review — YASHFEEN Foundation

**Review date:** 2026-12-09  
**Scope:** Static review of PR #1 and its current prototype foundation.  
**Status:** Technical review notes; not an independent penetration test, privacy audit, clinical review, or human approval.  
**Baseline reviewed:** PR #1 head `c9a40e3580d39ca6dc984fb5d71f86ed42f30a208809e20716c32352f2b2aebf`.  
**Follow-up changes after that baseline:** API-key redaction from `Settings.__repr__`, regression test, execution-plan evidence refresh, and ADR evidence refresh. CI for the final follow-up head must be verified separately.

## 1. Controls observed in source

| Area | Observation | Review status |
|---|---|---|
| Clinical boundary | DemoAgent is deterministic and non-clinical; DiagnosticAgent is disabled and raises an explicit disabled error. | Observed |
| Input contract | Strict Pydantic request contract and a 2,000-character message bound. | Observed |
| HTTP body bound | Pure ASGI middleware enforces a 16 KiB limit, including streamed requests without Content-Length. | Observed; regression tests present |
| Error handling | Validation responses omit submitted values and validation context. Oversized body response is generic. | Observed; tests present |
| Response headers | Security headers and a generated request ID are applied to HTTP responses, including body-limit rejections. | Observed; tests present |
| Prototype access gate | Production agent route checks a configured API key using constant-time comparison and fails closed for missing/short server key. | Observed; not user identity or RBAC |
| Secret representation | Follow-up change sets the Settings API-key field to repr=False and adds a regression test using a synthetic secret. | Change present; final CI pending |
| Container | Non-root user, read-only root filesystem in Compose, dropped capabilities, no-new-privileges, resource limits, localhost-only Compose binding. | Observed |
| CI | Workflow checks out the event SHA and fails if the fetched SHA differs. Python matrix, lint, tests, dependency audit, Docker build, Compose validation, and health smoke are configured. | Observed |

## 2. Findings and residual risks

### R-01 — No user identity, sessions, or resource authorization
**Severity:** Blocker for any patient/staff account or protected record use.  
The shared API key is a prototype access barrier only. There is no OIDC integration, user principal, MFA, session lifecycle, RBAC, tenant isolation, or per-resource authorization. Do not expose account or patient-resource routes until these controls are designed, implemented, and tested.

### R-02 — No distributed rate limiting or abuse controls
**Severity:** High before public exposure.  
The repository documents that no distributed rate limiter is implemented. The body-size limit does not prevent request floods, credential guessing, or quota exhaustion. Add edge and application rate controls with tests before any public deployment.

### R-03 — No patient-data processing foundation
**Severity:** Blocker for personal/health-data processing.  
No patient database, storage isolation, encryption-at-rest, key management, retention/deletion automation, backup/restore, or production audit store exists. Keep real patient data prohibited.

### R-04 — No production secret manager
**Severity:** High before deployment.  
The prototype reads the shared key from the environment. There is no managed secret lifecycle, rotation, revocation, or deployment integration. The current code must not be represented as a complete secret-management solution.

### R-05 — No PHI/PII detector or clinical-data controls
**Severity:** Blocker for health-data acceptance.  
The request path accepts bounded text; it does not detect or prevent personal/health information. The no-real-patient-data rule remains mandatory.

### R-06 — Dependency and build reproducibility
**Severity:** Medium; resolve before production.  
The project uses version ranges rather than a fully hash-locked dependency set. pip-audit checks known vulnerabilities at CI time but does not provide a reproducible dependency lock, SBOM, artifact provenance, or image signing. Evaluate lockfile and supply-chain controls in a separate scoped change.

### R-07 — Deployment and observability not independently verified
**Severity:** High before deployment.  
Compose is a local prototype configuration. There is no approved hosting provider, TLS edge configuration, production network policy, monitoring/alerting, log retention, incident response, or operational ownership. Application-level non-logging is not proof that reverse proxies or hosting layers do not collect metadata.

### R-08 — Clinical and regulatory approval absent
**Severity:** Absolute release gate for clinical features.  
No clinical intended-use approval, clinical validation, regulatory classification decision, or required authorization is evidenced. Diagnostic and clinical decision-support functions remain disabled/out of scope.

## 3. Immediate engineering follow-ups

- Verify CI on the final branch head after the Settings repr and ADR/documentation changes.
- Update the PR description and Issue #15 with the exact final SHA and workflow run identifiers.
- Resolve the non-blocking Starlette/httpx TestClient deprecation warning and GitHub Actions setup-python Node 20 deprecation notice in a separate change after confirming supported versions.
- Consider pinning GitHub Actions to immutable commit SHAs and adding dependency lock/SBOM/provenance controls.
- Keep YF-01 open until human code review accepts the diff and evidence.

## 4. Explicit non-claims

This review does not certify security, privacy compliance, clinical safety, regulatory compliance, production readiness, or suitability for real patient data. A successful CI run is necessary engineering evidence only. No merge or change to `main` is authorized by this document.
