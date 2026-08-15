import sqlite3

conn = sqlite3.connect("circular_economy.db")
cursor = conn.cursor()

facilities_data = [
    ("Otay Mesa Compost Facility", "composting", 500, "tons/day",
     "CalRecycle SWIS permit No. 37-AA-0988. Coordinates from address match; "
     "Places API category tag mismatched (returned as general contractor), treat as approximate.",
     32.5812181, -116.9198227),

    ("Miramar Greenery", "composting", 104000, "tons/year",
     "KPBS report 2017; newer 250,000 ton/yr facility approved, opening status unconfirmed live. "
     "Coordinates approximate, Places API category tag mismatched (returned as manufacturer).",
     32.8550306, -117.1571771),

    ("EDCO Escondido AD Facility", "anaerobic digestion", 93000, "tons/year",
     "Coast News Group 2021; capacity range 93,000-180,000 depending on phased buildout. "
     "Coordinates are EDCO's Escondido customer service office, not confirmed exact AD facility site.",
     33.1256091, -117.0997208),
]

cursor.executemany("""
    INSERT INTO facilities (name, facility_type, capacity, capacity_unit, source_citation,
                             latitude, longitude)
    VALUES (?, ?, ?, ?, ?, ?, ?)
""", facilities_data)

sources_data = [
    ("Vons (North Park)", "Supermarket (Tier 1, $2M+ annual sales threshold)",
     "North Park", 15.0, 1,
     "4145 30th St, San Diego, CA 92104. Estimated tonnage, not disclosed real figure.",
     32.7530781, -117.1295602),

    ("Barons Market North Park", "Grocery store (Tier 1, 10,000+ sq ft threshold)",
     "North Park", 10.0, 1,
     "3231 University Ave, San Diego, CA 92104. Estimated tonnage.",
     32.7483264, -117.1244071),

    ("Tarantino Wholesale Food Distributor", "Food distributor/wholesale vendor (Tier 1)",
     "Otay Mesa", 25.0, 1,
     "7651 St Andrews Ave, San Diego, CA 92154. Estimated tonnage; real wholesale distributor "
     "near Otay Mesa Compost Facility.",
     32.5657935, -116.9768519),

    ("Hilton San Diego Bayfront", "Hotel with on-site food service (Tier 2, 200+ rooms threshold)",
     "Downtown/Embarcadero", 20.0, 1,
     "1 Park Blvd, San Diego, CA 92101. Large convention hotel, estimated tonnage.",
     32.7040088, -117.1576613),

    ("One Door North", "Restaurant (Tier 2, 250+ seats or 5,000+ sq ft threshold)",
     "North Park", 8.0, 1,
     "3422 30th St, San Diego, CA 92104. Size threshold unconfirmed, lower confidence pick.",
     32.7415573, -117.1303933),
]

cursor.executemany("""
    INSERT INTO sources (name, sb1383_category, neighborhood, estimated_tons_per_year,
                          is_representative, notes, latitude, longitude)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
""", sources_data)

conn.commit()
conn.close()
print(f"Inserted {len(facilities_data)} facilities and {len(sources_data)} sources.")