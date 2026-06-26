"""Data utility functions for loading and cleaning customer_data.csv."""
import os
import re
import pandas as pd


def load_csv(filepath):
    """Load a CSV file into a pandas DataFrame.

    Raises FileNotFoundError if the file does not exist and
    pd.errors.EmptyDataError if the file has no content/columns.
    """
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"File not found: {filepath}")
    return pd.read_csv(filepath)


PHONE_DIGITS_RE = re.compile(r"\D")


def clean_phone(phone):
    """Normalize a phone number to a consistent ``XXX-XXX-XXXX`` format.

    Accepts formats like ``(123) 456-7890``, ``123.456.7890``,
    ``123 456 7890``, ``1234567890``. Returns ``None`` for missing,
    non-string, or invalid (wrong digit count) input.
    """
    if phone is None or not isinstance(phone, str):
        return None

    digits = PHONE_DIGITS_RE.sub("", phone)

    # Strip a leading US country code (1) if present on an 11-digit number.
    if len(digits) == 11 and digits.startswith("1"):
        digits = digits[1:]

    if len(digits) != 10:
        return None

    return f"{digits[0:3]}-{digits[3:6]}-{digits[6:10]}"


EMAIL_RE = re.compile(r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$")


def validate_email(email):
    """Return True if ``email`` looks like a valid email address."""
    if email is None or not isinstance(email, str):
        return False
    email = email.strip()
    if not email:
        return False
    return bool(EMAIL_RE.match(email))
