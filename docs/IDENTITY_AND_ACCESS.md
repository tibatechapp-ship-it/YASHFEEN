# Identity and Access Management Design

**Status:** Requirements and architecture decision pending; no user identity system is implemented.
**Current control:** A shared API key protects only the agent route in production mode. It is not user authentication or authorization.

## 1. Principal types

Future principal classes:
- Patient/end user.
- Clinician or other qualified professional.
- Support operator.
- System administrator.
- Service account / machine client.

A principal must have a stable internal subject identifier. Authentication identity must not itself grant access to a patient record.

## 2. Authentication requirements

- Prefer a standards-based OpenID Connect identity provider; do not implement custom password cryptography or token formats.
- Select provider only after documenting hosting region, data-processing terms, availability, MFA, account recovery, audit, and integration support.
- Require secure transport.
- Use short-lived access tokens and controlled refresh/session rotation.
- Define logout, revocation, account disablement, recovery, and credential-compromise flows.
- Apply MFA to privileged roles and evaluate stronger authentication for sensitive operations.
- Never place tokens in URLs, logs, analytics, or client-visible error messages.
- Validate issuer, audience, signature, expiry, not-before, and allowed algorithms.
- Fail closed on provider outage or invalid token for protected operations.

## 3. Authorization requirements

- Server-side authorization on every protected operation.
- Deny by default.
- RBAC for broad capabilities, with resource ownership/tenant checks for individual records.
- Separate patient, clinician, support, and administrator privileges.
- No implicit administrator access to clinical content.
- Support access, if ever needed, must be purpose-limited, time-limited, justified, and audited.
- Prevent insecure direct object reference (IDOR), horizontal escalation, and vertical escalation.
- Do not trust role or subject values supplied in request bodies.

## 4. Initial permission matrix

| Capability | Anonymous | Patient | Clinician | Support | Admin |
|---|---:|---:|---:|---:|---:|
| Public health/safety metadata | Allow | Allow | Allow | Allow | Allow |
| Own account settings | Deny | Allow | Allow | Deny | Limited |
| Own future health records | Deny | Own only | Assigned/authorized only | Deny by default | Deny by default |
| Clinical workflow | Deny | Not applicable | Only after clinical approval | Deny | Deny |
| User administration | Deny | Deny | Deny | Limited support process | Allow |
| Security configuration | Deny | Deny | Deny | Deny | Restricted admin |
| Audit review | Deny | Own permitted events only if designed | Scoped if approved | Limited metadata | Authorized security role |

This is a starting matrix, not a production policy. The clinician and patient scopes require explicit relationship, consent, and legal review before implementation.

## 5. Session and token lifecycle

Define and test:
- Maximum access-token lifetime.
- Refresh-token rotation and reuse detection.
- Idle and absolute session expiry.
- Revocation on logout, password reset, account disablement, and suspected compromise.
- Concurrent-session policy.
- Device/session inventory and user-visible revocation where applicable.
- Clock skew and key-rotation behavior.

## 6. Required tests

- Missing, malformed, expired, wrong-issuer, and wrong-audience token rejection.
- Signature and key-rotation validation.
- Anonymous access denial for protected routes.
- Patient A cannot access Patient B resources.
- Clinician cannot access unassigned records.
- Support cannot access clinical content by default.
- Admin privilege separation.
- Revoked sessions/tokens are rejected.
- No secrets or tokens appear in logs or errors.

## 7. Architecture decision required

Before implementation, record the selected OIDC provider, deployment topology, token/session model, account lifecycle, MFA policy, role ownership, and data residency/vendor assessment. Until that decision is approved, retain the current prototype access gate and do not describe the application as having user accounts.
