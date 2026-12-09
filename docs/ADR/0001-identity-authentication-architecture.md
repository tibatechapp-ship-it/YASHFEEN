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

## Current evidence refresh — 2026-12-09

This section records current vendor documentation findings for the pending decision. It does not select or approve a provider.

### Amazon Cognito

- AWS lists Cognito User Pools regional endpoints in both Middle East (Bahrain), `me-south-1`, and Middle East (UAE), `me-central-1`: https://docs.aws.amazon.com/general/latest/gr/cognito.html
- A User Pool is created in one AWS Region and stores user profile data in that Region. Optional integrations can route data elsewhere; for example, Cognito analytics events may be routed to `us-east-1` depending on Pinpoint support/configuration. Review every optional integration before enabling it: https://docs.aws.amazon.com/cognito/latest/developerguide/security-cognito-regional-data-considerations.html
- Cognito multi-Region replication is an add-on for eligible feature tiers, but the currently documented replica-region list does not include Bahrain or UAE. Do not assume that a Bahrain/UAE primary can use the documented Cognito multi-Region replication feature as a regional disaster-recovery pair: https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-multi-region.html
- Replication also has operational limitations, including restrictions on user creation/profile updates/password resets in the secondary pool and no TOTP MFA support in secondary replicas. Validate the current service documentation and exact feature availability before procurement.

### Keycloak

- Production operation requires TLS, a production-grade database, appropriately isolated administration/network paths, health checks, and operational hardening: https://www.keycloak.org/server/configuration-production
- Keycloak multi-cluster v2 requires a highly available database with synchronous replication and low commit latency (less than 5 ms suggested, below 10 ms required), adding operational and infrastructure complexity: https://www.keycloak.org/high-availability/multi-cluster-v2/introduction

### Saudi privacy-transfer review

- SDAIA's Regulation on Personal Data Transfer outside the Kingdom permits transfers subject to the law and regulations, minimization, and applicable safeguards; the official materials describe safeguards such as Standard Contractual Clauses and Binding Common Rules where applicable: https://dgp.sdaia.gov.sa/wps/portal/pdp/knowledgecenter/details/PDPL2/
- Official SDAIA Standard Contractual Clauses: https://sdaia.gov.sa/Documents/StandardContractualClausesForPersonalDataTransferEN.pdf

The project must map primary storage, replicas, logs, backups, support access, subprocessors, and optional identity-provider integrations. The presence of a regional endpoint is not proof that every feature, support path, backup, or analytics flow remains in that Region.

### Decision status

**PROPOSED — provider not selected.** The evidence currently supports these conditional paths:

- Prefer a managed provider only if the project owner accepts its documented regional/replication limitations, the exact data flows and contracts pass privacy review, and the recovery objectives can be met.
- Prefer self-hosted Keycloak only if the project has funded and named operational ownership for patching, HA database, backups, monitoring, incident response, and recovery drills.

A final choice requires the project owner's operational-capacity and recovery requirements, vendor terms, and qualified security/privacy/legal review. No provider integration or personal/health-data processing is authorized by this evidence refresh.
