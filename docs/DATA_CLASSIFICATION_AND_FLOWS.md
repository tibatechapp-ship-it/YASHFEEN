# Data Classification and Flow Boundaries

**Status:** Initial design; no patient-data processing is authorized by this document.
**Current mode:** Prototype with synthetic/test inputs only.

## 1. Classification levels

| Class | Examples | Handling baseline |
|---|---|---|
| Public | Public documentation, published API descriptions | Integrity and availability controls |
| Internal | Non-sensitive operational configuration, non-secret metadata | Access limited to project personnel |
| Confidential | Account identifiers, authentication metadata, private operational logs | Least-privilege access, protected transport/storage, retention limits |
| Restricted health data | Patient identity linked to symptoms, records, diagnoses, prescriptions, clinical messages | Prohibited until privacy, security, clinical, and legal gates are approved |

Credentials, signing keys, tokens, and encryption keys are secrets and must be stored only in an approved secret-management system, never in source control or ordinary logs.

## 2. Current data inventory

| Data element | Current status | Storage/logging |
|---|---|---|
| API request message | Accepted as bounded input | No intentional persistence or body logging |
| API key | Optional configuration; required for agent route in production mode | Environment/deployment secret; never log |
| Request ID | Generated per response | Response header only in current implementation |
| Patient record | Not implemented | Must not be submitted |
| User account/session | Not implemented | Must not be submitted |
| Clinical audit record | Not implemented | Must not be claimed |

## 3. Future data-flow requirements

For each future data element, document:
- Purpose and lawful basis/consent mechanism as applicable.
- Source and collection point.
- Data subject and controller/processor responsibilities.
- Systems, regions, and third parties that receive it.
- Whether it is identifiable, pseudonymized, or aggregated.
- Encryption in transit and at rest.
- Access roles and service identities.
- Retention, deletion, backup expiry, and legal holds.
- Audit events and whether the content itself is excluded from logs.

## 4. Separation principles

- Keep account identity separate from clinical content wherever feasible.
- Use opaque internal identifiers; avoid exposing sequential patient identifiers.
- Keep development, test, staging, and production datasets isolated.
- Use generated synthetic data in tests.
- Never copy production health data into lower environments.
- Do not send health data to external model or analytics providers without explicit review and authorization.

## 5. Prohibited until gate approval

- Real patient names, national IDs, contact details, medical records, symptoms, images, or clinical messages.
- Production database creation containing patient records.
- External model calls containing health information.
- Analytics or crash-reporting payloads containing health information.
- Public sample datasets containing identifiable or restricted records without documented rights and approvals.

## 6. Approval gate

Before restricted health data is processed, require an approved inventory and flow map, privacy impact assessment where required, security threat model, identity and access controls, encryption/key management, retention/deletion procedures, incident response, vendor assessment, and applicable legal/regulatory approval.
