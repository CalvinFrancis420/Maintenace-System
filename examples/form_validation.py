# SPDX-License-Identifier: Apache-2.0
"""Small, reusable input-validation helpers for desktop forms."""

from __future__ import annotations

from datetime import date


def required_text(value: str, label: str) -> str:
    """Return trimmed text or raise ValueError with a user-facing message."""
    cleaned = value.strip()
    if not cleaned:
        raise ValueError(f"{label} is required.")
    return cleaned


def iso_date(value: str, label: str = "Date") -> date:
    """Parse an ISO date (YYYY-MM-DD) and give a consistent error on failure."""
    try:
        return date.fromisoformat(value.strip())
    except ValueError as exc:
        raise ValueError(f"{label} must use YYYY-MM-DD format.") from exc


def validate_date_range(start: str, end: str) -> tuple[date, date]:
    """Parse a date range and ensure its end is not before its start."""
    start_date = iso_date(start, "Start date")
    end_date = iso_date(end, "End date")
    if end_date < start_date:
        raise ValueError("End date must be on or after the start date.")
    return start_date, end_date

