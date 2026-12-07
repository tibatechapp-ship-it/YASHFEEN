from fastapi import APIRouter

from app.orchestrator import Orchestrator
from app.schemas import AgentRequest, AgentResponse
from app.core.safety import DISCLAIMER

router = APIRouter()
orchestrator = Orchestrator()


@router.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok", "service": "yashfeen", "mode": "prototype"}


@router.get("/safety")
async def safety() -> dict[str, str]:
    return {"disclaimer": DISCLAIMER, "clinical_use": "not_permitted"}


@router.post("/agent", response_model=AgentResponse)
async def run_agent(request: AgentRequest) -> AgentResponse:
    return await orchestrator.handle(request.message)
