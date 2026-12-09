class AgentDisabledError(RuntimeError):
    """Raised when a capability is deliberately unavailable."""


class CircuitOpenError(RuntimeError):
    """Raised when a protected dependency is temporarily unavailable."""
