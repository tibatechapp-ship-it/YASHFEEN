# Initial architecture

## Scope

YASHFEEN 0.1 is a software-platform prototype, not a clinical decision support system.
It has no diagnostic, triage, prescribing, or treatment capability. Do not submit real
patient data.

## Request path

1. FastAPI validates a bounded request using a strict Pydantic contract.
2. The orchestrator dispatches to one deterministic demo agent.
3. The response includes an explicit non-clinical status and safety disclaimer.

## Deliberate omissions

- No LLM/provider integration or external tools.
- No patient database, medical-record ingestion, or retrieval-augmented generation.
- No clinical rules, confidence scores, symptom interpretation, or treatment advice.
- No authentication or production deployment claim.

## Gates before any clinical capability

Clinical workflows require a separately approved intended-use definition, clinical
governance, validated and traceable evidence, privacy/security threat modelling,
regulatory assessment, human oversight, and prospective validation. Static software
tests alone cannot establish clinical safety or efficacy.
