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
    notes TEXT,
    latitude REAL,
    longitude REAL
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS facilities (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    facility_type TEXT,
    capacity REAL,
    capacity_unit TEXT,
    source_citation TEXT,
    latitude REAL,
    longitude REAL
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS sinks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    sink_type TEXT,
    location TEXT,
    notes TEXT,
    latitude REAL,
    longitude REAL
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS edges (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    from_type TEXT NOT NULL,
    from_id INTEGER NOT NULL,
    to_type TEXT NOT NULL,
    to_id INTEGER NOT NULL,
    capacity REAL,
    cost REAL,
    distance_miles REAL,
    notes TEXT
)
""")

conn.commit()
conn.close()
print("Database and all four tables created: sources, facilities, sinks, edges.")
