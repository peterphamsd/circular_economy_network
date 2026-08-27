import sqlite3

conn = sqlite3.connect("circular_economy.db")
cursor = conn.cursor()

facility_addresses = [
    ("1500 Synthetic Rd, Ramona, CA 92065", "Synthetic Composting Facility D"),
    ("2500 Synthetic Pkwy, San Marcos, CA 92078", "Synthetic AD Facility E"),
    ("3500 Synthetic Trail, Jamul, CA 91935", "Synthetic Composting Facility F"),
]

for address, name in facility_addresses:
    cursor.execute("UPDATE facilities SET address = ? WHERE name = ?", (address, name))

conn.commit()
conn.close()
print("Backfilled addresses for synthetic facilities.")
