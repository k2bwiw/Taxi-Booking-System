# One-time script: turns old plain text passwords in the database into hashes.
# Safe to run more than once - passwords that are already hashed are skipped.
# Run with:  python -m database.hash_existing_passwords
from database.connection import get_connection, start_database
from database.passwords import hash_password, is_hashed

TABLES = {"admin": "admin_id", "customer": "customer_id", "driver": "driver_id"}

def main():
    if not start_database():
        return
    conn = get_connection()
    cur = conn.cursor()
    try:
        for table, id_column in TABLES.items():
            # hashes are longer than 100 characters, so make the column bigger first
            cur.execute(f"ALTER TABLE {table} MODIFY password VARCHAR(255)")

            cur.execute(f"SELECT {id_column}, password FROM {table}")
            changed = 0
            for row_id, password in cur.fetchall():
                if password and not is_hashed(password):
                    cur.execute(f"UPDATE {table} SET password = %s WHERE {id_column} = %s",
                                (hash_password(password), row_id))
                    changed += 1
            print(f"{table}: {changed} password(s) hashed")
        conn.commit()
    finally:
        cur.close()
        conn.close()

if __name__ == "__main__":
    main()
