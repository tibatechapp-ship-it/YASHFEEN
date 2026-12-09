import asyncio

import pytest

from backend.app.agents.diagnostic_agent import DiagnosticAgent
from backend.app.core.exceptions import AgentDisabledError


def test_diagnostic_agent_is_disabled() -> None:
    agent = DiagnosticAgent()
    assert agent.enabled is False
    with pytest.raises(AgentDisabledError):
        asyncio.run(agent.run("chest pain"))
