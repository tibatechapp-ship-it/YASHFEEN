# Audit Logging Specification

**Status:** Design only; no persistent audit store is implemented.
**Primary rule:** Audit metadata must not contain message bodies or clinical content.

## 1. Objectives

Provide accountability for authentication, authorization, administrative changes, security-relevant actions, and future access to sensitive records without copying health content into telemetry.

## 2. Allowlisted event fields

A future event may contain:
- Event ID (random/opaque).
- UTC timestamp from a trusted clock.
- Event type and schema version.
- Actor subject ID (pseudonymous internal identifier).
- Actor class/role snapshot where justified.
- Action and resource type.
- Opaque resource ID only where necessary.
- Outcome (success/denied/failure).
- Reason code from a controlled vocabulary.
- Request/correlation ID.
- Source service and environment.
- Integrity metadata where supported.

## 3. Prohibited fields

Never write:
- Request or response bodies.
- Symptoms, diagnoses, prescriptions, clinical notes, or attachments.
- Passwords, API keys, access/refresh tokens, cookies, or authorization headers.
- Raw national identifiers, contact details, or unnecessary IP/device fingerprints.
- Unfiltered exception objects that may contain request values.

## 4. Event catalogue

Minimum future event families:
- Authentication success/failure/logout/recovery.
- Session creation/refresh/revocation.
- Authorization denied.
- Role/permission change.
- Account lifecycle changes.
- Administrative configuration change.
- Access to restricted records (metadata only, after record system exists).
- Export/deletion/retention actions.
- Security alerts and incident workflow transitions.

## 5. Integrity and access

- Use append-oriented storage with restricted write identities.
- Separate audit writers from audit readers and system administrators.
- Protect events against unauthorized modification/deletion.
- Monitor gaps, clock drift, ingestion failures, and unusual access.
- Export and retention operations must be separately authorized and audited.
- Avoid placing audit payloads in general application logs.

## 6. Retention and deletion

Retention periods must be set by data category, purpose, applicable legal requirements, and approved policy. Do not invent a universal retention period. Legal holds and deletion exceptions must be documented and access-controlled.

## 7. Acceptance tests

- Assert no message body or known synthetic sensitive marker appears in captured logs.
- Assert authorization denials produce metadata events.
- Assert secrets are redacted.
- Assert event schema rejects unknown fields.
- Assert unauthorized readers cannot query audit events.
- Assert retention and integrity controls with storage-level tests.

## 8. Current implementation status

The current application adds a response request ID but does not persist an audit event. Do not claim an audit trail exists until a storage backend, access controls, retention, integrity, and tests are implemented.
