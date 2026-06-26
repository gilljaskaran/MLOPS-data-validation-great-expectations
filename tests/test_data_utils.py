import os
import sys

import pandas as pd
import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from data_utils import load_csv, clean_phone, validate_email


# ---------------------------------------------------------------------------
# load_csv
# ---------------------------------------------------------------------------

class TestLoadCsv:
    def test_file_not_found(self):
        with pytest.raises(FileNotFoundError):
            load_csv("does_not_exist.csv")

    def test_empty_file(self, tmp_path):
        empty_file = tmp_path / "empty.csv"
        empty_file.write_text("")
        with pytest.raises(pd.errors.EmptyDataError):
            load_csv(str(empty_file))

    def test_successful_loading(self, tmp_path):
        csv_file = tmp_path / "sample.csv"
        csv_file.write_text("customer_id,age\nC001,30\nC002,40\n")
        df = load_csv(str(csv_file))
        assert list(df.columns) == ["customer_id", "age"]
        assert len(df) == 2


# ---------------------------------------------------------------------------
# clean_phone
# ---------------------------------------------------------------------------

class TestCleanPhone:
    @pytest.mark.parametrize(
        "raw,expected",
        [
            ("1234567890", "123-456-7890"),
            ("(123) 456-7890", "123-456-7890"),
            ("123.456.7890", "123-456-7890"),
            ("123 456 7890", "123-456-7890"),
            ("1-123-456-7890", "123-456-7890"),
            ("11234567890", "123-456-7890"),
        ],
    )
    def test_valid_formats_normalize_consistently(self, raw, expected):
        assert clean_phone(raw) == expected

    @pytest.mark.parametrize(
        "raw",
        ["12345", "12345678901234", "abcdefghij", "", None, 1234567890],
    )
    def test_invalid_inputs_return_none(self, raw):
        assert clean_phone(raw) is None


# ---------------------------------------------------------------------------
# validate_email
# ---------------------------------------------------------------------------

class TestValidateEmail:
    @pytest.mark.parametrize(
        "email",
        [
            "user@example.com",
            "first.last@example.co.uk",
            "user+tag@example.com",
            "user_123@sub.example.com",
        ],
    )
    def test_valid_emails(self, email):
        assert validate_email(email) is True

    @pytest.mark.parametrize(
        "email",
        [
            "invalid-email",
            "@domain.com",
            "user@",
            "user@domain",
            "user domain.com",
            "user@@example.com",
        ],
    )
    def test_invalid_emails(self, email):
        assert validate_email(email) is False

    @pytest.mark.parametrize("email", [None, "", "   ", 12345])
    def test_edge_cases(self, email):
        assert validate_email(email) is False
