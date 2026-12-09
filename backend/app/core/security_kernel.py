"""Input and safety boundaries for the non-clinical prototype.

This module intentionally does not attempt to diagnose, triage, or sanitize medical text.
It preserves the submitted text and applies only bounded structural validation.
"""

from dataclasses import dataclass

MAX_MESSAGE_CHARS = 2_000
DISCLAIMER = (
    "YASHFEEN is an experimental software prototype, not for clinical use. "
    "No diagnosis, triage, prescribing, or treatment assessment was performed."
)


class SecurityValidationError(ValueError):
    """Raised when a request violates the platform's input contract."""


@dataclass(frozen=True)
class ValidatedMessage:
    value: str


class SecurityKernel:
    """Small deterministic boundary; not a substitute for deployment security controls."""

    @staticmethod
    def validate_message(message: str) -> ValidatedMessage:
        if not isinstance(message, str):
            raise SecurityValidationError("message must be text")
        if not message.strip():
            raise SecurityValidationError("message must not be empty")
        if len(message) > MAX_MESSAGE_CHARS:
            raise SecurityValidationError(
                f"message exceeds the {MAX_MESSAGE_CHARS}-character limit"
            )
        # Preserve exact content. Mutating clinical text can change its meaning.
        return ValidatedMessage(value=message)
