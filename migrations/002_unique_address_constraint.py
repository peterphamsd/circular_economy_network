# migrations/003_unique_address_constraint.py
import sqlite3

conn = sqlite3.connect("circular_economy.db")
cursor = conn.cursor()

cursor.execute("CREATE UNIQUE INDEX IF NOT EXISTS idx_sources_address ON sources(address)")
cursor.execute("CREATE UNIQUE INDEX IF NOT EXISTS idx_facilities_address ON facilities(address)")

conn.commit()
conn.close()
print("Unique constraint added on address for sources and facilities.")