"""Conservative router: all messages go to a non-clinical demo response."""

from backend.app.agents.base_agent import BaseAgent


class RouterAgent:
    name = "router"

    def __init__(self, fallback_agent: BaseAgent) -> None:
        self._fallback_agent = fallback_agent

    async def run(self, message: str) -> str:
        # Do not infer symptoms or classify clinical urgency from user text.
        return await self._fallback_agent.run(message)
