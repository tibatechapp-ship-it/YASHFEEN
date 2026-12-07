# Privacy and Data Handling Policy — Engineering Baseline

**Status:** Draft engineering policy, not legal advice or a compliance certification.
**Current restriction:** Prototype only. Do not submit real patient information.

## 1. Purpose limitation and minimization

Collect and process only data necessary for a specifically documented and approved purpose. Do not collect health data merely because the platform may support it later. Each new data field or integration requires a documented purpose and review.

## 2. Current prototype behavior

- The API accepts a bounded text message for a deterministic, non-clinical demo response.
- Request bodies are not intentionally logged or persisted by the application.
- There is no patient database, PHI/PII detector, user identity system, clinical audit store, or encryption-at-rest implementation.
- This absence is not a guarantee that infrastructure providers or external deployment layers retain no metadata. Deployment configuration must be reviewed before use.
- Never use real patient data in local development, CI, issue reports, screenshots, or public repository artifacts.

## 3. Future processing requirements

Before any personal or health data processing:
- Identify the responsible entities and controller/processor roles.
- Document purpose, lawful basis, notice/consent requirements, and data-subject rights as applicable.
- Complete data inventory and flow mapping.
- Assess privacy impact and cross-border transfer implications where applicable.
- Review hosting, vendors, subprocessors, and data residency.
- Implement access controls, encryption, logging restrictions, retention, deletion, and incident response.
- Establish procedures for access, correction, deletion, and complaints where applicable.
- Obtain qualified legal/privacy review against current Saudi requirements and any other target jurisdiction.

## 4. Retention and deletion

For each category, define:
- Purpose and retention trigger.
- Maximum retention period and rationale.
- Automated deletion mechanism.
- Backup expiry behavior.
- Exceptions for legal holds and incident investigations.
- Evidence of deletion without retaining the deleted content.

No period is set here because it must be derived from approved purpose and applicable law.

## 5. External services and AI providers

No health data may be sent to a model provider, analytics service, support tool, or other third party until the recipient, purpose, data terms, region, retention, training use, security, and transfer basis have been reviewed and approved. Default to no external sharing.

## 6. Incident handling

Define reporting channels, severity, containment, investigation, evidence preservation, notification decision-making, recovery, and post-incident review. Notification timelines and obligations must be confirmed by qualified counsel for applicable jurisdictions.

## 7. User-facing transparency

Before any real user service, provide clear notices describing data collected, purpose, recipients, retention, rights, contact channels, and limitations in Arabic and English as appropriate.

## 8. Approval gate

This policy becomes operational only after named owners approve the data inventory, lawful processing basis, notices, retention schedule, vendors, technical controls, and applicable regulatory assessment. It does not certify compliance with Saudi PDPL or any other framework.
