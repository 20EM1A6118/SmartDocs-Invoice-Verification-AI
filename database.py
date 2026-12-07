
import sqlite3
from datetime import datetime


DATABASE_NAME = "invoices.db"


def initialize_database():
    """Create the invoice database and table."""

    connection = sqlite3.connect(DATABASE_NAME)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS invoices (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            vendor TEXT NOT NULL,
            invoice_number TEXT NOT NULL,
            vendor_key TEXT NOT NULL,
            invoice_key TEXT NOT NULL,
            file_name TEXT,
            grand_total REAL,
            checked_at TEXT,
            UNIQUE(vendor_key, invoice_key)
        )
    """)

    connection.commit()
    connection.close()


def is_duplicate_invoice(vendor, invoice_number):
    """Check whether this invoice was already recorded."""

    if not vendor.strip() or not invoice_number.strip():
        return False

    vendor_key = vendor.strip().lower()
    invoice_key = invoice_number.strip().lower()

    connection = sqlite3.connect(DATABASE_NAME)

    result = connection.execute(
        """
        SELECT id FROM invoices
        WHERE vendor_key = ? AND invoice_key = ?
        """,
        (vendor_key, invoice_key)
    ).fetchone()

    connection.close()

    return result is not None


def save_invoice(vendor, invoice_number, file_name, grand_total):
    """Save a checked invoice in the database."""

    if not vendor.strip() or not invoice_number.strip():
        return False

    vendor_key = vendor.strip().lower()
    invoice_key = invoice_number.strip().lower()

    connection = sqlite3.connect(DATABASE_NAME)

    try:
        connection.execute(
            """
            INSERT INTO invoices
            (vendor, invoice_number, vendor_key, invoice_key,
             file_name, grand_total, checked_at)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                vendor,
                invoice_number,
                vendor_key,
                invoice_key,
                file_name,
                grand_total,
                datetime.now().isoformat(timespec="seconds")
            )
        )

        connection.commit()
        return True

    except sqlite3.IntegrityError:
        return False

    finally:
        connection.close()

import sqlite3
from datetime import datetime


DATABASE_NAME = "invoices.db"


def initialize_database():
    """Create the invoice database and table."""

    connection = sqlite3.connect(DATABASE_NAME)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS invoices (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            vendor TEXT NOT NULL,
            invoice_number TEXT NOT NULL,
            vendor_key TEXT NOT NULL,
            invoice_key TEXT NOT NULL,
            file_name TEXT,
            grand_total REAL,
            checked_at TEXT,
            UNIQUE(vendor_key, invoice_key)
        )
    """)

    connection.commit()
    connection.close()


def is_duplicate_invoice(vendor, invoice_number):
    """Check whether this invoice was already recorded."""

    if not vendor.strip() or not invoice_number.strip():
        return False

    vendor_key = vendor.strip().lower()
    invoice_key = invoice_number.strip().lower()

    connection = sqlite3.connect(DATABASE_NAME)

    result = connection.execute(
        """
        SELECT id FROM invoices
        WHERE vendor_key = ? AND invoice_key = ?
        """,
        (vendor_key, invoice_key)
    ).fetchone()

    connection.close()

    return result is not None


def save_invoice(vendor, invoice_number, file_name, grand_total):
    """Save a checked invoice in the database."""

    if not vendor.strip() or not invoice_number.strip():
        return False

    vendor_key = vendor.strip().lower()
    invoice_key = invoice_number.strip().lower()

    connection = sqlite3.connect(DATABASE_NAME)

    try:
        connection.execute(
            """
            INSERT INTO invoices
            (vendor, invoice_number, vendor_key, invoice_key,
             file_name, grand_total, checked_at)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                vendor,
                invoice_number,
                vendor_key,
                invoice_key,
                file_name,
                grand_total,
                datetime.now().isoformat(timespec="seconds")
            )
        )

        connection.commit()
        return True

    except sqlite3.IntegrityError:
        return False

    finally:
        connection.close()
