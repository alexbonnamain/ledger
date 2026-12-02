
"""SQLite database schema for the LEDGER application."""

import sqlite3


def create_schema(connection: sqlite3.Connection) -> None:
    """Create the initial accounting database tables."""
    if not isinstance(connection, sqlite3.Connection):
        raise TypeError("A SQLite connection is required.")

    try:
        # Store accounting accounts without mutable balances.
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS accounts (
                id TEXT PRIMARY KEY NOT NULL,
                name TEXT NOT NULL
                    CHECK (length(trim(name)) > 0),
                type TEXT NOT NULL
                    CHECK (
                        type IN (
                            'asset',
                            'liability',
                            'equity',
                            'revenue',
                            'expense'
                        )
                    )
            ) STRICT
            """
        )

        # Store accounting transaction identifiers.
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS journal_transactions (
                id TEXT PRIMARY KEY NOT NULL
            ) STRICT
            """
        )

        # Store individual debit and credit entries.
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS journal_entries (
                id INTEGER PRIMARY KEY,
                transaction_id TEXT NOT NULL,
                account_id TEXT NOT NULL,
                amount_cents INTEGER NOT NULL
                    CHECK (amount_cents > 0),
                entry_type TEXT NOT NULL
                    CHECK (entry_type IN ('debit', 'credit')),

                FOREIGN KEY (transaction_id)
                    REFERENCES journal_transactions(id)
                    ON DELETE RESTRICT,

                FOREIGN KEY (account_id)
                    REFERENCES accounts(id)
                    ON DELETE RESTRICT
            ) STRICT
            """
        )

        # Improve transaction and account entry lookups.
        connection.execute(
            """
            CREATE INDEX IF NOT EXISTS idx_entries_transaction
            ON journal_entries (transaction_id)
            """
        )

        connection.execute(
            """
            CREATE INDEX IF NOT EXISTS idx_entries_account
            ON journal_entries (account_id)
            """
        )

        connection.commit()

    except Exception:
        connection.rollback()
        raise
