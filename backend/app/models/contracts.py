"""Strict transport contracts for the prototype."""

from pydantic import BaseModel, ConfigDict, Field

from backend.app.core.security_kernel import DISCLAIMER, MAX_MESSAGE_CHARS


class AgentRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=False)

    message: str = Field(min_length=1, max_length=MAX_MESSAGE_CHARS)


class AgentResponse(BaseModel):
    model_config = ConfigDict(extra="forbid")

    status: str
    agent: str
    message: str
    disclaimer: str = DISCLAIMER
