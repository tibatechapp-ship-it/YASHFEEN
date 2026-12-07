"""Single-purpose orchestration for the non-clinical demo agent."""

from backend.app.agents.demo_agent import DemoAgent
from backend.app.agents.router_agent import RouterAgent
from backend.app.core.security_kernel import SecurityKernel
from backend.app.models.contracts import AgentResponse


class Orchestrator:
    def __init__(self) -> None:
        self._security = SecurityKernel()
        self._router = RouterAgent(DemoAgent())

    async def handle(self, message: str) -> AgentResponse:
        validated = self._security.validate_message(message)
        result = await self._router.run(validated.value)
        return AgentResponse(
            status="prototype",
            agent="demo",
            message=result,
        )
