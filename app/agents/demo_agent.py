"""Deterministic demo agent; intentionally contains no medical logic."""

from app.agents.base import BaseAgent


class DemoAgent(BaseAgent):
    name = "demo"

    async def run(self, message: str) -> str:
        # Do not infer symptoms, diagnoses, urgency, or treatment from user text.
        return (
            "The platform prototype received your message. No medical assessment "
            "was performed. Use a qualified healthcare professional for health concerns."
        )
