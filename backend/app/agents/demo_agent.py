"""Deterministic response agent used only to validate platform plumbing."""

from backend.app.agents.base_agent import BaseAgent


class DemoAgent(BaseAgent):
    name = "demo"

    async def run(self, message: str) -> str:
        del message
        return (
            "The request reached the YASHFEEN prototype. No medical interpretation, "
            "diagnosis, triage, or treatment recommendation was performed."
        )
