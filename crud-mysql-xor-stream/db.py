# db.py

import mysql.connector
from mysql.connector import Error
from config import DB_CONFIG, SECRET_KEY
from crypto import xor_stream_encrypt, xor_stream_decrypt


def get_connection():
    """Membuat koneksi ke database MySQL."""
    return mysql.connector.connect(**DB_CONFIG)


def create_user(name: str, email: str, secret_note: str) -> bool:
    """INSERT user baru dengan secret_note yang dienkripsi."""
    conn = None
    cursor = None
    try:
        conn = get_connection()
        cursor = conn.cursor()

        encrypted_note = xor_stream_encrypt(secret_note, SECRET_KEY)

        sql = """
            INSERT INTO users (name, email, secret_note)
            VALUES (%s, %s, %s)
        """
        cursor.execute(sql, (name, email, encrypted_note))
        conn.commit()
        return True

    except Error as e:
        print(f"Error MySQL (create_user): {e}")
        return False
    finally:
        if cursor is not None:
            cursor.close()
        if conn is not None and conn.is_connected():
            conn.close()


def get_all_users():
    """SELECT semua user dan decrypt secret_note."""
    users = []
    conn = None
    cursor = None
    try:
        conn = get_connection()
        cursor = conn.cursor()

        sql = "SELECT id, name, email, secret_note, created_at FROM users ORDER BY id ASC"
        cursor.execute(sql)
        rows = cursor.fetchall()

        for row in rows:
            user_id, name, email, encrypted_note, created_at = row
            decrypted_note = xor_stream_decrypt(encrypted_note, SECRET_KEY)
            users.append({
                "id": user_id,
                "name": name,
                "email": email,
                "secret_note": decrypted_note,
                "created_at": created_at
            })

    except Error as e:
        print(f"Error MySQL (get_all_users): {e}")
    finally:
        if cursor is not None:
            cursor.close()
        if conn is not None and conn.is_connected():
            conn.close()

    return users


def get_user_by_id(user_id: int):
    """Ambil satu user berdasarkan ID (untuk prefill form edit)."""
    conn = None
    cursor = None
    try:
        conn = get_connection()
        cursor = conn.cursor()

        sql = "SELECT id, name, email, secret_note, created_at FROM users WHERE id = %s"
        cursor.execute(sql, (user_id,))
        row = cursor.fetchone()

        if row:
            user_id, name, email, encrypted_note, created_at = row
            decrypted_note = xor_stream_decrypt(encrypted_note, SECRET_KEY)
            return {
                "id": user_id,
                "name": name,
                "email": email,
                "secret_note": decrypted_note,
                "created_at": created_at
            }

        return None

    except Error as e:
        print(f"Error MySQL (get_user_by_id): {e}")
        return None
    finally:
        if cursor is not None:
            cursor.close()
        if conn is not None and conn.is_connected():
            conn.close()


def update_user(user_id: int, name: str, email: str, secret_note: str) -> bool:
    """UPDATE data user (termasuk re-encrypt secret_note)."""
    conn = None
    cursor = None
    try:
        conn = get_connection()
        cursor = conn.cursor()

        encrypted_note = xor_stream_encrypt(secret_note, SECRET_KEY)

        sql = """
            UPDATE users
            SET name = %s,
                email = %s,
                secret_note = %s
            WHERE id = %s
        """
        cursor.execute(sql, (name, email, encrypted_note, user_id))
        conn.commit()

        return cursor.rowcount > 0

    except Error as e:
        print(f"Error MySQL (update_user): {e}")
        return False
    finally:
        if cursor is not None:
            cursor.close()
        if conn is not None and conn.is_connected():
            conn.close()


def delete_user(user_id: int) -> bool:
    """DELETE user berdasarkan ID."""
    conn = None
    cursor = None
    try:
        conn = get_connection()
        cursor = conn.cursor()

        sql = "DELETE FROM users WHERE id = %s"
        cursor.execute(sql, (user_id,))
        conn.commit()

        return cursor.rowcount > 0

    except Error as e:
        print(f"Error MySQL (delete_user): {e}")
        return False
    finally:
        if cursor is not None:
            cursor.close()
        if conn is not None and conn.is_connected():
            conn.close()
