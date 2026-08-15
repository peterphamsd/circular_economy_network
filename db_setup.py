import sqlite3

conn = sqlite3.connect("circular_economy.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS sources (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    sb1383_category TEXT,
    neighborhood TEXT,
    estimated_tons_per_year REAL,
    is_representative INTEGER,
    notes TEXT
)
""")

conn.commit()
conn.close()
print("Database and sources table created.")