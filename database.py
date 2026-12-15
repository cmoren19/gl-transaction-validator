import sqlite3


def create_database(db_path):
    """Create the GL accounts table."""

    with sqlite3.connect(db_path) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS gl_accounts (
                account_code TEXT PRIMARY KEY,
                description TEXT NOT NULL,
                status TEXT NOT NULL
                    CHECK (status IN ('ACTIVE', 'INACTIVE'))
            )
        """)


def insert_account(db_path, account_code, description, status):
    """Insert an account into the database."""

    with sqlite3.connect(db_path) as conn:
        conn.execute(
            """
            INSERT INTO gl_accounts
                (account_code, description, status)
            VALUES (?, ?, ?)
            """,
            (account_code, description, status)
        )


def get_account_status(db_path, account_code):
    """Retrieve the status of a GL account."""

    with sqlite3.connect(db_path) as conn:
        cursor = conn.execute(
            """
            SELECT status
            FROM gl_accounts
            WHERE account_number = ?
            """,
            (account_code,)
        )

        result = cursor.fetchone()

    return result[0] if result else None
