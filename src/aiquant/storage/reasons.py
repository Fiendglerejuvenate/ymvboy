# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
"""Reason codes for missing values [G p.7].

Missing is never zero: any missing value carries one of these codes.
"""

from __future__ import annotations

from enum import StrEnum


class MissingReason(StrEnum):
    """The seven reasons [G p.7] allows for a missing value."""

    PRE_LISTING = "pre_listing"
    NO_TRADE = "no_trade"
    OUTAGE = "outage"
    LATE_PUBLICATION = "late_publication"
    SCHEMA_ERROR = "schema_error"
    TERMINATED = "terminated"
    UNKNOWN = "unknown"
