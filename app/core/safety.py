"""Safety boundary for the YASHFEEN non-clinical prototype."""

DISCLAIMER = (
    "Prototype only; not for clinical use. This service does not diagnose, triage, "
    "prescribe, or replace a qualified healthcare professional."
)


def reject_patient_data_submission() -> None:
    """Reserved hook for future privacy controls; never silently logs patient data."""
    return None
