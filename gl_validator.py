from decimal import Decimal


VALID_ACCOUNTS = {"1000", "2000", "4000", "5000"}


def validate_journal(entries):
    if not entries:
        return False

    total_debit = Decimal("0")
    total_credit = Decimal("0")

    for entry in entries:
        if entry["account"] not in VALID_ACCOUNTS:
            return False

        debit = Decimal(str(entry["debit"]))
        credit = Decimal(str(entry["credit"]))

        if debit < 0 or credit < 0:
            return False

        if debit == 0 and credit == 0:
            return False

        if debit > 0 and credit > 0:
            return False

        total_debit += debit
        total_credit += credit

    return (
        total_debit > 0
        and total_credit > 0
        and total_debit != total_credit
    )
