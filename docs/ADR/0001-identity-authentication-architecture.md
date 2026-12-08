# ADR-0001: Identity and Authentication Architecture

**Status:** PROPOSED — pending accountable human approval  
**Date:** 2026-12-08  
**Scope:** YASHFEEN prototype platform; non-clinical capabilities only  
**Related:** Issue #2; implementation tracked by Issues #3–#6

## Context

YASHFEEN currently has no end-user identity, session lifecycle, or role-based authorization. The existing production-mode API key is a temporary shared-secret gate for a prototype endpoint; it is not user identity, patient consent, or RBAC.

The platform must not process real patient data until identity, authorization, privacy, security, and operational controls have been implemented and independently reviewed.

The project owner has stated that exclusive in-Kingdom storage is not an absolute requirement. This does not waive Saudi PDPL obligations or the requirements applicable to transfers outside the Kingdom.

## Decision principles

1. Use OpenID Connect (OIDC) for authentication; do not implement password cryptography or token signing from scratch.
2. Keep identity-provider data to the minimum account and authentication attributes required.
3. Use an opaque subject identifier (sub) as the application principal. Do not put symptoms, diagnoses, medical-record identifiers, or other health data in tokens or identity-provider profile attributes.
4. Validate issuer, audience, signature, expiry, not-before, and permitted algorithms server-side.
5. Enforce authorization in the application API, deny by default, and check resource ownership/relationships on every protected operation.
6. Keep access tokens short-lived; define refresh, rotation, logout, revocation, recovery, and account disablement behavior before implementation.
7. Keep secrets outside Git and application images, using a managed secret store appropriate to the selected hosting environment.
8. Log only allowlisted security metadata. Never log request/response bodies, tokens, secrets, or health content.
9. No provider integration or patient-data processing until the decision and privacy/vendor review are approved.

## Candidates under evaluation

### Option A — Managed OIDC provider (Amazon Cognito)

**Potential benefits**
- Managed identity service reduces the operational burden of running the identity control plane.
- Supports standard OIDC flows and MFA capabilities.
- Regional endpoints exist in the wider Middle East, but each target region and required feature must be verified for the actual account and deployment.

**Risks and verification required**
- Confirm the exact region, service availability, feature parity, SLA, support model, and recovery behavior before selection.
- Confirm where user-pool data, analytics, logs, support access, backups, and optional features are processed.
- Evaluate MFA and recovery behavior under regional outage and failover. Do not assume multi-region replication provides full feature parity or synchronous consistency.
- Obtain and review data-processing terms, subprocessors, cross-border transfer safeguards, and applicable contractual commitments.
- Estimate total cost using expected monthly active users, selected feature tier, MFA delivery, advanced security, and any replication or recovery features.

**Regional caution**
- Do not select Bahrain as the primary region without a fresh documented availability and recovery assessment following the previously reported infrastructure incident.
- UAE availability must not be inferred from the existence of a regional endpoint alone; validate the exact service and features.

### Option B — Self-hosted Keycloak

**Potential benefits**
- Greater control over deployment topology, identity data placement, configuration, and integration.
- Standards-based OIDC support and flexible authentication flows.

**Risks and verification required**
- The project team becomes responsible for patching, hardening, monitoring, database availability, backups, restore drills, capacity, incident response, and 24/7 operational ownership.
- High availability requires a supported topology and a highly available database; multi-cluster designs add latency, operational complexity, and cost.
- Hosting location, processor terms, backup locations, administrator access, and support access still require privacy and transfer review.

**Cost model**
- Estimate infrastructure, database, load balancer, backups, monitoring, security tooling, and recurring human operations separately. Do not compare infrastructure-only costs against a fully managed service price.

## Provisional architecture direction

Adopt an application-facing OIDC integration boundary so the application is not coupled to a vendor-specific SDK or token format. The provider remains **undecided**.

The application should consume a validated principal containing only:
- iss — expected issuer
- sub — opaque stable subject identifier
- aud — expected application audience
- exp / nbf — token validity boundaries
- minimal, explicitly approved authorization attributes if required

Roles and resource permissions must be resolved and enforced server-side. Do not trust client-supplied role names or tenant/resource identifiers as proof of access.

The identity provider must not receive clinical content. Health data, when and only if later approved, belongs in a separately governed application data layer.

## Required acceptance tests before approval

- Valid and invalid issuer, audience, signature, algorithm, expiry, and not-before.
- Key rotation and unknown signing-key behavior.
- Access-token expiry and refresh-token rotation/reuse detection.
- Local and global logout; session and credential revocation.
- MFA enrollment, challenge, recovery, and lost-device flows.
- Account recovery, lockout, brute-force protection, and disabled/deleted accounts.
- Clock skew and provider/network outage behavior.
- Role and tenant isolation, horizontal/vertical privilege escalation, and IDOR.
- Secret rotation without exposure in logs, errors, CI output, or container layers.
- Audit events contain metadata only and exclude tokens, request bodies, and health content.
- Backup/restore and regional outage exercises for the selected deployment model.

## Privacy and jurisdictional gate

Before selecting a provider, document:
- controller/processor roles, purposes, lawful basis, notices, and retention;
- data categories and locations for primary storage, replicas, logs, backups, support, and subprocessors;
- cross-border transfer mechanism and safeguards where applicable;
- vendor contracts and security commitments;
- privacy impact assessment and qualified Saudi privacy/legal review.

The statement that data need not remain exclusively in Saudi Arabia is not approval for unrestricted international transfer.

## Decision required

The accountable project owner and qualified security/privacy reviewers must choose one of:
1. Managed OIDC provider, after regional, contractual, feature, recovery, and cost checks; or
2. Self-hosted Keycloak, after an operational ownership and high-availability plan is funded and reviewed.

Record the selected provider, region/topology, session model, accountable owner, residual risks, and approval date here before implementing Issue #3.

## Consequences

- Until approval, Issues #3–#6 remain blocked from provider-specific implementation.
- The prototype remains non-clinical and must not accept real patient data.
- This ADR is a proposal, not a security certification, privacy approval, or clinical release authorization.
