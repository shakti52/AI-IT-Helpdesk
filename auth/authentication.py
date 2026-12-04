
import sqlite3
import bcrypt
import hashlib
import secrets
import time

from pathlib import Path


# ==========================================
# DATABASE CONFIGURATION
# ==========================================

PROJECT_DIR = Path(__file__).resolve().parent.parent
DATABASE = PROJECT_DIR / "employees.db"

SESSION_DURATION = 30 * 24 * 60 * 60


def get_connection():
    return sqlite3.connect(DATABASE)


# ==========================================
# DATABASE TABLE CREATION
# ==========================================

def create_employee_table():

    connection = get_connection()
    cursor = connection.cursor()

    try:

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS employees (
                employee_id TEXT PRIMARY KEY,
                password TEXT NOT NULL
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS employee_directory (
                username TEXT PRIMARY KEY,
                name TEXT NOT NULL,
                department TEXT NOT NULL
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS employee_tickets (
                ticket_id TEXT PRIMARY KEY,
                username TEXT NOT NULL,
                category TEXT,
                summary TEXT,
                status TEXT DEFAULT 'Open',
                priority TEXT DEFAULT 'Not specified',
                FOREIGN KEY(username)
                    REFERENCES employee_directory(username)
            )
        """)

        # Persistent login sessions
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS login_sessions (
                token_hash TEXT PRIMARY KEY,
                employee_id TEXT NOT NULL,
                created_at INTEGER NOT NULL,
                expires_at INTEGER NOT NULL,
                revoked_at INTEGER,
                FOREIGN KEY(employee_id)
                    REFERENCES employees(employee_id)
            )
        """)

        # Existing ticket priority migration
        cursor.execute("PRAGMA table_info(employee_tickets)")
        columns = [column[1] for column in cursor.fetchall()]

        if "priority" not in columns:
            cursor.execute("""
                ALTER TABLE employee_tickets
                ADD COLUMN priority TEXT DEFAULT 'Not specified'
            """)

        connection.commit()

    finally:
        connection.close()


# ==========================================
# EMPLOYEE DIRECTORY SEEDING
# ==========================================

def seed_employee_directory():

    connection = get_connection()
    cursor = connection.cursor()

    employees = [
        ("amit.s", "Amit", "Engineering"),
        ("neha.r", "Neha", "Finance"),
        ("rahul.m", "Rahul", "Sales"),
        ("sana.k", "Sana", "HR"),
        ("vikram.p", "Vikram", "Engineering"),
        ("divya.n", "Divya", "Marketing"),
        ("arjun.t", "Arjun", "Operations")
    ]

    try:

        cursor.executemany("""
            INSERT OR IGNORE INTO employee_directory
            (username, name, department)
            VALUES (?, ?, ?)
        """, employees)

        cursor.execute("""
            INSERT OR IGNORE INTO employee_tickets
            (
                ticket_id,
                username,
                category,
                summary,
                status,
                priority
            )
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            "INC-1042",
            "rahul.m",
            "Email",
            "Outlook not syncing",
            "Open",
            "Not specified"
        ))

        connection.commit()

    finally:
        connection.close()


# ==========================================
# EMPLOYEE REGISTRATION
# ==========================================

def register_employee(employee_id, password):

    connection = get_connection()
    cursor = connection.cursor()

    try:

        cursor.execute("""
            SELECT username
            FROM employee_directory
            WHERE username = ?
        """, (employee_id,))

        employee = cursor.fetchone()

        if not employee:
            return False

        cursor.execute("""
            SELECT employee_id
            FROM employees
            WHERE employee_id = ?
        """, (employee_id,))

        if cursor.fetchone():
            return False

        password_hash = bcrypt.hashpw(
            password.encode("utf-8"),
            bcrypt.gensalt()
        )

        cursor.execute("""
            INSERT INTO employees (employee_id, password)
            VALUES (?, ?)
        """, (employee_id, password_hash.decode("utf-8")))

        connection.commit()

        return True

    finally:
        connection.close()


# ==========================================
# EMPLOYEE LOGIN
# ==========================================


def login_employee(employee_id, password):

    connection = get_connection()
    cursor = connection.cursor()

    try:

        cursor.execute("""
            SELECT username
            FROM employee_directory
            WHERE username = ?
        """, (employee_id,))

        if not cursor.fetchone():
            return False

        cursor.execute("""
            SELECT password
            FROM employees
            WHERE employee_id = ?
        """, (employee_id,))

        result = cursor.fetchone()

        if not result:
            return False

        stored_password = result[0]

        # Support both SQLite TEXT and BLOB password hashes
        if isinstance(stored_password, str):
            stored_password = stored_password.encode("utf-8")

        return bcrypt.checkpw(
            password.encode("utf-8"),
            stored_password
        )

    finally:
        connection.close()


# ==========================================
# PERSISTENT SESSION MANAGEMENT
# ==========================================

def hash_session_token(token):

    return hashlib.sha256(
        token.encode("utf-8")
    ).hexdigest()


def create_login_session(employee_id):

    connection = get_connection()
    cursor = connection.cursor()

    try:

        # Generate an unpredictable session token
        token = secrets.token_urlsafe(32)

        token_hash = hash_session_token(token)

        current_time = int(time.time())
        expiry_time = current_time + SESSION_DURATION

        cursor.execute("""
            INSERT INTO login_sessions (
                token_hash,
                employee_id,
                created_at,
                expires_at,
                revoked_at
            )
            VALUES (?, ?, ?, ?, NULL)
        """, (
            token_hash,
            employee_id,
            current_time,
            expiry_time
        ))

        connection.commit()

        # Return raw token only to the application
        return token

    finally:
        connection.close()


def validate_login_session(token):

    if not token:
        return None

    token_hash = hash_session_token(token)

    current_time = int(time.time())

    connection = get_connection()
    cursor = connection.cursor()

    try:

        cursor.execute("""
            SELECT sessions.employee_id
            FROM login_sessions AS sessions
            INNER JOIN employees
                ON employees.employee_id = sessions.employee_id
            INNER JOIN employee_directory
                ON employee_directory.username = employees.employee_id
            WHERE sessions.token_hash = ?
              AND sessions.expires_at > ?
              AND sessions.revoked_at IS NULL
        """, (token_hash, current_time))

        result = cursor.fetchone()

        return result[0] if result else None

    finally:
        connection.close()


def revoke_login_session(token):

    if not token:
        return

    token_hash = hash_session_token(token)

    connection = get_connection()
    cursor = connection.cursor()

    try:

        cursor.execute("""
            UPDATE login_sessions
            SET revoked_at = ?
            WHERE token_hash = ?
              AND revoked_at IS NULL
        """, (int(time.time()), token_hash))

        connection.commit()

    finally:
        connection.close()


# ==========================================
# EMPLOYEE PROFILE
# ==========================================

def get_employee_profile(username):

    connection = get_connection()
    cursor = connection.cursor()

    try:

        cursor.execute("""
            SELECT username, name, department
            FROM employee_directory
            WHERE username = ?
        """, (username,))

        result = cursor.fetchone()

        if not result:
            return None

        return {
            "username": result[0],
            "name": result[1],
            "department": result[2]
        }

    finally:
        connection.close()


# ==========================================
# OPEN TICKETS
# ==========================================

def get_open_tickets(username):

    connection = get_connection()
    cursor = connection.cursor()

    try:

        cursor.execute("""
            SELECT
                ticket_id,
                category,
                summary,
                status,
                priority
            FROM employee_tickets
            WHERE username = ?
              AND status = 'Open'
            ORDER BY ticket_id DESC
        """, (username,))

        results = cursor.fetchall()

        return [
            {
                "ticket_id": row[0],
                "category": row[1],
                "summary": row[2],
                "status": row[3],
                "priority": row[4]
            }
            for row in results
        ]

    finally:
        connection.close()
