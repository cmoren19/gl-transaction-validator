from unittest.mock import patch
from gl_validator import validate_journal


@patch("gl_validator.get_account_status")
def test_balanced_journal(mock_status):

    mock_status.return_value = "ACTIVE"

    entries = [
        {"account": "1000", "debit": 500, "credit": 0},
        {"account": "4000", "debit": 0, "credit": 500}
    ]

    assert validate_journal(entries, "unused.db") is True


@patch("gl_validator.get_account_status")
def test_unbalanced_journal(mock_status):

    mock_status.return_value = "ACTIVE"

    entries = [
        {"account": "1000", "debit": 500, "credit": 0},
        {"account": "4000", "debit": 0, "credit": 400}
    ]

    assert validate_journal(entries, "unused.db") is False


@patch("gl_validator.get_account_status")
def test_invalid_account(mock_status):

    mock_status.return_value = None

    entries = [
        {"account": "9999", "debit": 500, "credit": 0},
        {"account": "4000", "debit": 0, "credit": 500}
    ]

    assert validate_journal(entries, "unused.db") is False


@patch("gl_validator.get_account_status")
def test_zero_amounts(mock_status):

    mock_status.return_value = "ACTIVE"

    entries = [
        {"account": "1000", "debit": 0, "credit": 0},
        {"account": "4000", "debit": 0, "credit": 0}
    ]

    assert validate_journal(entries, "unused.db") is False
