import pytest

from database import create_database, insert_account
from gl_validator import validate_journal


@pytest.fixture
def test_database(tmp_path):

    db_path = tmp_path / "test_gl.db"

    create_database(db_path)

    insert_account(
        db_path,
        "1000",
        "Cash",
        "ACTIVE"
    )

    insert_account(
        db_path,
        "2000",
        "Accounts Payable",
        "ACTIVE"
    )

    insert_account(
        db_path,
        "5000",
        "Expenses",
        "INACTIVE"
    )

    return db_path


def test_valid_journal(test_database):

    entries = [
        {"account": "1000", "debit": 500, "credit": 0},
        {"account": "2000", "debit": 0, "credit": 500}
    ]

    result = validate_journal(
        entries,
        test_database
    )

    assert result is True


def test_inactive_account(test_database):

    entries = [
        {"account": "1000", "debit": 500, "credit": 0},
        {"account": "5000", "debit": 0, "credit": 500}
    ]

    result = validate_journal(
        entries,
        test_database
    )

    assert result is False


def test_nonexistent_account(test_database):

    entries = [
        {"account": "1000", "debit": 500, "credit": 0},
        {"account": "9999", "debit": 0, "credit": 500}
    ]

    result = validate_journal(
        entries,
        test_database
    )

    assert result is False


def test_unbalanced_journal(test_database):

    entries = [
        {"account": "1000", "debit": 500, "credit": 0},
        {"account": "2000", "debit": 0, "credit": 400}
    ]

    result = validate_journal(
        entries,
        test_database
    )

    assert result is False
