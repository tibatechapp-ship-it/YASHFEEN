"""Disabled placeholder. It deliberately performs no clinical assessment."""

from backend.app.core.exceptions import AgentDisabledError


class DiagnosticAgent:
    name = "diagnostic"
    enabled = False

    async def run(self, message: str) -> str:
        del message
        raise AgentDisabledError(
            "Clinical diagnostic capability is disabled pending clinical governance, "
            "validated evidence, regulatory review, and prospective validation."
        )
