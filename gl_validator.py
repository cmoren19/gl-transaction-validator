from decimal import Decimal
from database import get_account_status


def validate_journal(entries, db_path):

    if not entries:
        return False

    total_debit = Decimal("0")
    total_credit = Decimal("0")

    for entry in entries:

        account_status = get_account_status(
            db_path,
            entry["account"]
        )

        if account_status != "ACTIVE":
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
        and total_debit == total_credit
    )
