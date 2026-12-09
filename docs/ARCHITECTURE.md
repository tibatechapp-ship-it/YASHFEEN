# Architecture

## Runtime path

FastAPI request -> Pydantic contract -> SecurityKernel structural validation -> Orchestrator
-> RouterAgent -> deterministic DemoAgent -> response contract.

The router deliberately does not infer symptoms, urgency, or clinical intent. All requests receive
a non-clinical acknowledgement. The DiagnosticAgent is present only as a disabled extension point.

## Components

- `backend/app/api`: HTTP endpoints.
- `backend/app/models`: request and response contracts.
- `backend/app/core`: safety boundary and typed exceptions.
- `backend/app/agents`: base interface, router, demo agent, disabled diagnostic placeholder.
- `backend/app/utils`: generic circuit breaker utility.
- `tests`: API, safety, disabled-capability, and resilience tests.

## Not implemented

There is no model-provider integration, medical knowledge retrieval, patient database, authentication,
clinical workflow, or production observability. These must not be inferred from this codebase.
