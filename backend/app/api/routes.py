from fastapi import APIRouter, Depends, HTTPException

from backend.app.core.auth import require_api_access
from backend.app.core.security_kernel import DISCLAIMER, SecurityValidationError
from backend.app.models.contracts import AgentRequest, AgentResponse
from backend.app.orchestrator import Orchestrator

router = APIRouter()
orchestrator = Orchestrator()


@router.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok", "service": "yashfeen", "mode": "prototype"}


@router.get("/safety")
async def safety() -> dict[str, str]:
    return {"clinical_use": "not_permitted", "disclaimer": DISCLAIMER}


@router.post(
    "/agent",
    response_model=AgentResponse,
    dependencies=[Depends(require_api_access)],
)
async def run_agent(request: AgentRequest) -> AgentResponse:
    try:
        return await orchestrator.handle(request.message)
    except SecurityValidationError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
