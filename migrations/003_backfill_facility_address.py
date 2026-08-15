import sqlite3

conn = sqlite3.connect("circular_economy.db")
cursor = conn.cursor()

facility_addresses = [
    ("434 Alta Rd, San Diego, CA 92154", "Otay Mesa Compost Facility"),
    ("5180 Convoy St, San Diego, CA 92111", "Miramar Greenery"),
    ("1021 W Mission Ave, Escondido, CA 92025", "EDCO Escondido AD Facility"),
]

for address, name in facility_addresses:
    cursor.execute("UPDATE facilities SET address = ? WHERE name = ?", (address, name))

conn.commit()
conn.close()
print("Backfilled addresses for existing facilities.")  