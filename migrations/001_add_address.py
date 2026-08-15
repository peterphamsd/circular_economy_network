import sqlite3

conn = sqlite3.connect("circular_economy.db")
cursor = conn.cursor()

def column_exists(table, column):
    cursor.execute(f"PRAGMA table_info({table})")
    columns = [row[1] for row in cursor.fetchall()]
    return column in columns

for table in ["sources", "facilities", "sinks"]:
    if not column_exists(table, "address"):
        cursor.execute(f"ALTER TABLE {table} ADD COLUMN address TEXT")
        print(f"Added address column to {table}.")
    else:
        print(f"{table} already has address column, skipped.")

source_addresses = [
    ("4145 30th St, San Diego, CA 92104", "Vons (North Park)"),
    ("3231 University Ave, San Diego, CA 92104", "Barons Market North Park"),
    ("7651 St Andrews Ave, San Diego, CA 92154", "Tarantino Wholesale Food Distributor"),
    ("1 Park Blvd, San Diego, CA 92101", "Hilton San Diego Bayfront"),
    ("3422 30th St, San Diego, CA 92104", "One Door North"),
]
for address, name in source_addresses:
    cursor.execute("UPDATE sources SET address = ? WHERE name = ?", (address, name))

facility_addresses = [
    ("434 Alta Rd, San Diego, CA 92154", "Otay Mesa Compost Facility"),
    ("5180 Convoy St, San Diego, CA 92111", "Miramar Greenery"),
    ("1021 W Mission Ave, Escondido, CA 92025", "EDCO Escondido AD Facility"),
]
for address, name in facility_addresses:
    cursor.execute("UPDATE facilities SET address = ? WHERE name = ?", (address, name))

conn.commit()
conn.close()
print("Migration 001 complete (safe to re-run).")