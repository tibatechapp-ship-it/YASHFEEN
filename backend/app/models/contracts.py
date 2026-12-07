"""Strict transport contracts for the prototype."""

from pydantic import BaseModel, ConfigDict, Field

from backend.app.core.security_kernel import DISCLAIMER


class AgentRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=False)

    message: str = Field(min_length=1, max_length=2_000)


class AgentResponse(BaseModel):
    model_config = ConfigDict(extra="forbid")

    status: str
    agent: str
    message: str
    disclaimer: str = DISCLAIMER
