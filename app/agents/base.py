"""Minimal agent interface with explicit failure propagation."""

from abc import ABC, abstractmethod


class BaseAgent(ABC):
    name = "base"

    @abstractmethod
    async def run(self, message: str) -> str:
        """Process a non-clinical request and return a bounded response."""
        raise NotImplementedError
