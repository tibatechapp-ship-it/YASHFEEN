"""Base interface for future agents; no provider execution is implied."""

from abc import ABC, abstractmethod


class BaseAgent(ABC):
    name = "base"

    @abstractmethod
    async def run(self, message: str) -> str:
        raise NotImplementedError
