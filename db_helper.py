import sqlite3

def add_source(name, sb1383_category, neighborhood, estimated_tons_per_year,
                is_representative, notes, latitude, longitude):
    conn = sqlite3.connect("circular_economy.db")
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO sources (name, sb1383_category, neighborhood, estimated_tons_per_year,
                              is_representative, notes, latitude, longitude)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (name, sb1383_category, neighborhood, estimated_tons_per_year,
          is_representative, notes, latitude, longitude))
    conn.commit()
    conn.close()
    print(f"Added source: {name}")