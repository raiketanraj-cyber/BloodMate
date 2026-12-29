
import sqlite3
import hashlib
import secrets

DB_NAME = "bloodmate.db"


def get_connection():
    return sqlite3.connect(DB_NAME)


# PASSWORD SECURITY
def hash_password(password):
    salt = secrets.token_hex(16)

    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        salt.encode(),
        200000
    ).hex()

    return salt + ":" + password_hash


def verify_password(password, stored_hash):
    try:
        salt, original_hash = stored_hash.split(":")

        new_hash = hashlib.pbkdf2_hmac(
            "sha256",
            password.encode(),
            salt.encode(),
            200000
        ).hex()

        return secrets.compare_digest(new_hash, original_hash)

    except (ValueError, AttributeError):
        return False


# DATABASE CREATION
def create_tables():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS donors (
            donor_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER NOT NULL,
            gender TEXT NOT NULL,
            blood_group TEXT NOT NULL,
            phone TEXT NOT NULL,
            city TEXT NOT NULL,
            available TEXT DEFAULT 'Yes'
        )
    """)

    cursor.execute("PRAGMA table_info(donors)")
    columns = [column[1] for column in cursor.fetchall()]

    if "email" not in columns:
        cursor.execute("ALTER TABLE donors ADD COLUMN email TEXT")

    if "password_hash" not in columns:
        cursor.execute(
            "ALTER TABLE donors ADD COLUMN password_hash TEXT"
        )

    cursor.execute("""
        CREATE UNIQUE INDEX IF NOT EXISTS unique_donor_email
        ON donors(email)
        WHERE email IS NOT NULL
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS admins (
            admin_id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


# DONOR REGISTRATION
def register_donor(name, age, gender, blood_group,
                   phone, city, email, password):

    conn = get_connection()
    cursor = conn.cursor()

    try:
        password_hash = hash_password(password)

        cursor.execute("""
            INSERT INTO donors
            (name, age, gender, blood_group, phone,
             city, email, password_hash)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            name, age, gender, blood_group,
            phone, city, email, password_hash
        ))

        conn.commit()
        return True

    except sqlite3.IntegrityError:
        return False

    finally:
        conn.close()


# DONOR LOGIN
def login_donor(email, password):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT donor_id, name, age, gender,
               blood_group, phone, city,
               available, password_hash
        FROM donors
        WHERE email = ?
    """, (email,))

    donor = cursor.fetchone()
    conn.close()

    if donor and donor[8] and verify_password(password, donor[8]):
        return donor[:8]

    return None


# DONOR PROFILE
def get_donor_by_id(donor_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT donor_id, name, age, gender,
               blood_group, phone, city, available
        FROM donors
        WHERE donor_id = ?
    """, (donor_id,))

    donor = cursor.fetchone()
    conn.close()

    return donor


# UPDATE AVAILABILITY
def update_availability(donor_id, availability):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE donors
        SET available = ?
        WHERE donor_id = ?
    """, (availability, donor_id))

    conn.commit()
    conn.close()


# SEARCH DONORS
def search_donors(blood_group, city):
    conn = get_connection()
    cursor = conn.cursor()

    query = """
        SELECT name, age, gender, blood_group, phone, city
        FROM donors
        WHERE blood_group = ?
        AND available = 'Yes'
    """

    values = [blood_group]

    if city.strip():
        query += " AND city LIKE ?"
        values.append("%" + city.strip() + "%")

    cursor.execute(query, values)
    donors = cursor.fetchall()

    conn.close()
    return donors


# ADMIN FUNCTIONS
def admin_exists():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM admins")
    count = cursor.fetchone()[0]

    conn.close()
    return count > 0


def create_admin(username, password):
    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("""
            INSERT INTO admins (username, password_hash)
            VALUES (?, ?)
        """, (username, hash_password(password)))

        conn.commit()
        return True

    except sqlite3.IntegrityError:
        return False

    finally:
        conn.close()


def login_admin(username, password):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT admin_id, username, password_hash
        FROM admins
        WHERE username = ?
    """, (username,))

    admin = cursor.fetchone()
    conn.close()

    if admin and verify_password(password, admin[2]):
        return admin[:2]

    return None


# ADMIN DONOR MANAGEMENT
def get_all_donors():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT donor_id, name, age, gender,
               blood_group, phone, city, available
        FROM donors
        ORDER BY donor_id DESC
    """)

    donors = cursor.fetchall()
    conn.close()

    return donors


def delete_donor(donor_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM donors WHERE donor_id = ?",
        (donor_id,)
    )

    conn.commit()
    conn.close()
def create_admin_table():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS admins (
            admin_id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()

def create_request_table():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS blood_requests (
            request_id INTEGER PRIMARY KEY AUTOINCREMENT,
            patient_name TEXT NOT NULL,
            blood_group TEXT NOT NULL,
            units INTEGER NOT NULL,
            hospital TEXT NOT NULL,
            city TEXT NOT NULL,
            contact TEXT NOT NULL,
            urgency TEXT NOT NULL,
            status TEXT DEFAULT 'Pending',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()


def add_blood_request(patient_name, blood_group, units,
                      hospital, city, contact, urgency):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO blood_requests
        (patient_name, blood_group, units, hospital,
         city, contact, urgency)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (patient_name, blood_group, units,
          hospital, city, contact, urgency))

    conn.commit()
    conn.close()


def get_all_requests():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM blood_requests
        ORDER BY created_at DESC
    """)

    requests = cursor.fetchall()
    conn.close()

    return requests


def update_request_status(request_id, status):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE blood_requests
        SET status = ?
        WHERE request_id = ?
    """, (status, request_id))

    conn.commit()
    conn.close()
def track_blood_request(request_id, contact):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM blood_requests
        WHERE request_id = ? AND contact = ?
    """, (request_id, contact))

    request = cursor.fetchone()
    conn.close()

    return request