"""Small explicit orchestrator; no model providers or tools are invoked."""

from app.agents.demo_agent import DemoAgent
from app.schemas import AgentResponse
from app.core.safety import DISCLAIMER


class Orchestrator:
    def __init__(self) -> None:
        self._agent = DemoAgent()

    async def handle(self, message: str) -> AgentResponse:
        result = await self._agent.run(message)
        return AgentResponse(
            status="prototype",
            agent=self._agent.name,
            message=result,
            disclaimer=DISCLAIMER,
        )
