import sqlite3

conn = sqlite3.connect("circular_economy.db")
cursor = conn.cursor()

SYNTHETIC_NOTE = "Synthetic data - not a real location, generated to increase network density for modeling purposes."

# Facilities are inserted WITHOUT an address; migrations/004_backfill_synthetic_facility_address.py
# backfills it afterward, mirroring how the original real facilities got their addresses in 001.
facilities_data = [
    ("Synthetic Composting Facility D", "composting", 75000, "tons/year", SYNTHETIC_NOTE,
     32.9595, -117.0124, 1),

    ("Synthetic AD Facility E", "anaerobic digestion", 60000, "tons/year", SYNTHETIC_NOTE,
     33.0292, -117.0611, 1),

    ("Synthetic Composting Facility F", "composting", 45000, "tons/year", SYNTHETIC_NOTE,
     32.6989, -116.9464, 1),
]

cursor.executemany("""
    INSERT INTO facilities (name, facility_type, capacity, capacity_unit, source_citation,
                             latitude, longitude, is_synthetic)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
""", facilities_data)

sources_data = [
    ("Synthetic Grocery Co. (Chula Vista)", "Grocery store (Tier 1, 10,000+ sq ft threshold)",
     "Chula Vista", 12.0, 1, SYNTHETIC_NOTE, 32.6401, -117.0842,
     "100 Synthetic Ave, Chula Vista, CA 91910", 1),

    ("Synthetic Distribution Center (Kearny Mesa)", "Food distributor/wholesale vendor (Tier 1)",
     "Kearny Mesa", 30.0, 1, SYNTHETIC_NOTE, 32.8328, -117.1256,
     "200 Synthetic Way, San Diego, CA 92111", 1),

    ("Synthetic Hospital Cafeteria (Mission Valley)",
     "Hospital with on-site food service (Tier 2, large-facility threshold)",
     "Mission Valley", 14.0, 1, SYNTHETIC_NOTE, 32.7717, -117.1526,
     "300 Synthetic Dr, San Diego, CA 92108", 1),

    ("Synthetic University Dining Hall (Clairemont)",
     "University dining facility (Tier 2, large-facility threshold)",
     "Clairemont", 18.0, 1, SYNTHETIC_NOTE, 32.8155, -117.1969,
     "400 Synthetic Ln, San Diego, CA 92117", 1),

    ("Synthetic Resort Hotel (La Jolla)", "Hotel with on-site food service (Tier 2, 200+ rooms threshold)",
     "La Jolla", 22.0, 1, SYNTHETIC_NOTE, 32.8328, -117.2713,
     "500 Synthetic Blvd, La Jolla, CA 92037", 1),
]

cursor.executemany("""
    INSERT INTO sources (name, sb1383_category, neighborhood, estimated_tons_per_year,
                          is_representative, notes, latitude, longitude, address, is_synthetic)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
""", sources_data)

sinks_data = [
    ("Synthetic Farm Sink 1", "farm (compost application)", "Ramona", SYNTHETIC_NOTE,
     33.0417, -116.8676, "10 Synthetic Farm Rd, Ramona, CA 92065", 1),
    ("Synthetic Farm Sink 2", "farm (compost application)", "Valley Center", SYNTHETIC_NOTE,
     33.2192, -117.0281, "20 Synthetic Farm Rd, Valley Center, CA 92082", 1),
    ("Synthetic Farm Sink 3", "farm (compost application)", "Jamul", SYNTHETIC_NOTE,
     32.7998, -116.8703, "30 Synthetic Farm Rd, Jamul, CA 91935", 1),
    ("Synthetic Farm Sink 4", "farm (compost application)", "Fallbrook", SYNTHETIC_NOTE,
     33.3764, -117.2511, "40 Synthetic Farm Rd, Fallbrook, CA 92028", 1),
    ("Synthetic Farm Sink 5", "farm (compost application)", "Pauma Valley", SYNTHETIC_NOTE,
     33.2814, -116.9614, "50 Synthetic Farm Rd, Pauma Valley, CA 92061", 1),

    ("Synthetic Landscaping Sink 1", "landscaping (compost application)", "Balboa Park area", SYNTHETIC_NOTE,
     32.7341, -117.1449, "60 Synthetic Park Way, San Diego, CA 92101", 1),
    ("Synthetic Landscaping Sink 2", "landscaping (compost application)", "Chula Vista", SYNTHETIC_NOTE,
     32.6259, -117.0087, "70 Synthetic Park Way, Chula Vista, CA 91915", 1),
    ("Synthetic Landscaping Sink 3", "landscaping (compost application)", "Carlsbad", SYNTHETIC_NOTE,
     33.1281, -117.3242, "80 Synthetic Park Way, Carlsbad, CA 92008", 1),
    ("Synthetic Landscaping Sink 4", "landscaping (compost application)", "Poway", SYNTHETIC_NOTE,
     32.9628, -117.0359, "90 Synthetic Park Way, Poway, CA 92064", 1),

    ("Synthetic Energy Sink 1", "renewable energy (biogas use)", "Otay Mesa", SYNTHETIC_NOTE,
     32.5697, -116.9425, "100 Synthetic Energy Rd, San Diego, CA 92154", 1),
    ("Synthetic Energy Sink 2", "renewable energy (biogas use)", "Escondido", SYNTHETIC_NOTE,
     33.1192, -117.0864, "110 Synthetic Energy Rd, Escondido, CA 92025", 1),
    ("Synthetic Energy Sink 3", "renewable energy (biogas use)", "San Marcos", SYNTHETIC_NOTE,
     33.1434, -117.1661, "120 Synthetic Energy Rd, San Marcos, CA 92069", 1),

    ("Synthetic Landfill Sink 1", "landfill (residual disposal)", "Otay Mesa", SYNTHETIC_NOTE,
     32.5583, -116.9375, "130 Synthetic Landfill Rd, San Diego, CA 92154", 1),
    ("Synthetic Landfill Sink 2", "landfill (residual disposal)", "Miramar", SYNTHETIC_NOTE,
     32.8811, -117.1367, "140 Synthetic Landfill Rd, San Diego, CA 92126", 1),
    ("Synthetic Landfill Sink 3", "landfill (residual disposal)", "Santee area", SYNTHETIC_NOTE,
     32.8933, -116.9803, "150 Synthetic Landfill Rd, Santee, CA 92071", 1),
]

cursor.executemany("""
    INSERT INTO sinks (name, sink_type, location, notes, latitude, longitude, address, is_synthetic)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
""", sinks_data)

conn.commit()
conn.close()
print(f"Inserted {len(facilities_data)} synthetic facilities, "
      f"{len(sources_data)} synthetic sources, and {len(sinks_data)} synthetic sinks.")
