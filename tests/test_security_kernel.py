import pytest

from backend.app.core.security_kernel import SecurityKernel, SecurityValidationError


def test_message_is_preserved_without_medical_text_mutation() -> None:
    value = "  Patient's exact wording: pain < 2 hours  "
    assert SecurityKernel.validate_message(value).value == value


def test_empty_message_rejected() -> None:
    with pytest.raises(SecurityValidationError):
        SecurityKernel.validate_message("   ")


def test_oversized_message_rejected() -> None:
    with pytest.raises(SecurityValidationError):
        SecurityKernel.validate_message("a" * 2001)
