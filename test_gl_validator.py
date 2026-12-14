from gl_validator import validate_journal


def test_balanced_journal():
    entries = [
        {"account": "1000", "debit": 500, "credit": 0},
        {"account": "4000", "debit": 0, "credit": 500},
    ]

    assert validate_journal(entries) is True


def test_unbalanced_journal():
    entries = [
        {"account": "1000", "debit": 500, "credit": 0},
        {"account": "4000", "debit": 0, "credit": 400},
    ]

    assert validate_journal(entries) is False


def test_invalid_account():
    entries = [
        {"account": "9999", "debit": 500, "credit": 0},
        {"account": "4000", "debit": 0, "credit": 500},
    ]

    assert validate_journal(entries) is False


def test_zero_amounts():
    entries = [
        {"account": "1000", "debit": 0, "credit": 0},
        {"account": "4000", "debit": 0, "credit": 0},
    ]

    assert validate_journal(entries) is False
