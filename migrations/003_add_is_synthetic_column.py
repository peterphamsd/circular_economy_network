import sqlite3

conn = sqlite3.connect("circular_economy.db")
cursor = conn.cursor()

def column_exists(table, column):
    cursor.execute(f"PRAGMA table_info({table})")
    columns = [row[1] for row in cursor.fetchall()]
    return column in columns

for table in ["sources", "facilities", "sinks"]:
    if not column_exists(table, "is_synthetic"):
        cursor.execute(f"ALTER TABLE {table} ADD COLUMN is_synthetic INTEGER NOT NULL DEFAULT 0")
        print(f"Added is_synthetic column to {table}.")
    else:
        print(f"{table} already has is_synthetic column, skipped.")

conn.commit()
conn.close()
print("Migration 003 complete (safe to re-run).")
