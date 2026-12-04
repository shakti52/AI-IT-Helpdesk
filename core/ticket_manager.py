
import sqlite3
import uuid
from pathlib import Path


PROJECT_DIR = Path(__file__).resolve().parent.parent
DATABASE = PROJECT_DIR / "employees.db"


# ==========================================
# DATABASE CONNECTION
# ==========================================

def get_connection():
    return sqlite3.connect(DATABASE)


# ==========================================
# DATABASE MIGRATION
# ==========================================

def ensure_ticket_schema():

    connection = get_connection()
    cursor = connection.cursor()

    try:

        cursor.execute("""
            PRAGMA table_info(employee_tickets)
        """)

        columns = [
            column[1] for column in cursor.fetchall()
        ]

        if "priority" not in columns:

            cursor.execute("""
                ALTER TABLE employee_tickets
                ADD COLUMN priority TEXT DEFAULT 'Not specified'
            """)

        if "created_at" not in columns:

            cursor.execute("""
                ALTER TABLE employee_tickets
                ADD COLUMN created_at TEXT
            """)

        connection.commit()

    finally:
        connection.close()


# ==========================================
# DUPLICATE TICKET CHECK
# ==========================================

def find_duplicate_ticket(username, category, summary):

    ensure_ticket_schema()

    connection = get_connection()
    cursor = connection.cursor()

    normalized_summary = " ".join(
        summary.lower().split()
    )

    try:

        cursor.execute("""
            SELECT
                ticket_id,
                category,
                summary,
                status,
                priority,
                created_at
            FROM employee_tickets
            WHERE username = ?
            AND status = 'Open'
        """, (username,))

        tickets = cursor.fetchall()

        for ticket in tickets:

            existing_summary = " ".join(
                (ticket[2] or "").lower().split()
            )

            if (
                ticket[1] == category
                and existing_summary == normalized_summary
            ):

                return {
                    "ticket_id": ticket[0],
                    "category": ticket[1],
                    "summary": ticket[2],
                    "status": ticket[3],
                    "priority": ticket[4] or "Not specified",
                    "created_at": ticket[5]
                }

        return None

    finally:
        connection.close()


# ==========================================
# CREATE TICKET
# ==========================================

def create_ticket(username, category, priority, summary):

    ensure_ticket_schema()

    priority = str(priority or "Not specified").strip()

    duplicate = find_duplicate_ticket(
        username,
        category,
        summary
    )

    if duplicate:

        return {
            "success": True,
            "duplicate": True,
            "ticket_id": duplicate["ticket_id"],
            "priority": duplicate["priority"],
            "message": "An open ticket already exists for this issue."
        }

    ticket_id = f"INC-{uuid.uuid4().hex[:8].upper()}"

    connection = get_connection()
    cursor = connection.cursor()

    try:

        cursor.execute("""
            INSERT INTO employee_tickets
            (
                ticket_id,
                username,
                category,
                summary,
                status,
                priority,
                created_at
            )
            VALUES (?, ?, ?, ?, ?, ?, datetime('now'))
        """, (
            ticket_id,
            username,
            category,
            summary,
            "Open",
            priority
        ))

        connection.commit()

        return {
            "success": True,
            "duplicate": False,
            "ticket_id": ticket_id,
            "priority": priority,
            "message": "Ticket created successfully."
        }

    except sqlite3.Error as error:

        connection.rollback()

        return {
            "success": False,
            "duplicate": False,
            "ticket_id": None,
            "priority": None,
            "message": str(error)
        }

    finally:
        connection.close()


# ==========================================
# TESTING
# ==========================================

if __name__ == "__main__":

    result = create_ticket(
        username="amit.s",
        category="IT_SUPPORT",
        priority="P2",
        summary="VPN connection not working"
    )

    print("\nTicket Result:")
    print(result)

    duplicate_result = create_ticket(
        username="amit.s",
        category="IT_SUPPORT",
        priority="P2",
        summary="VPN connection not working"
    )

    print("\nDuplicate Check:")
    print(duplicate_result)
