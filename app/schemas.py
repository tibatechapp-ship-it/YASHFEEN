"""Public API contracts. Requests are deliberately non-clinical."""

from pydantic import BaseModel, ConfigDict, Field


class AgentRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    message: str = Field(min_length=1, max_length=2000)


class AgentResponse(BaseModel):
    status: str
    agent: str
    message: str
    disclaimer: str
