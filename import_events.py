# AI assistance: Claude (Anthropic) helped review this file and fix specific bugs.

import csv
import sqlite3

conn = sqlite3.connect("events.db")
db = conn.cursor()

db.execute("DROP TABLE IF EXISTS events")
db.execute("""
    CREATE TABLE events(
        id INTEGER PRIMARY KEY,
        month INTEGER NOT NULL,
        day INTEGER NOT NULL,
        type TEXT NOT NULL,
        year INTEGER NOT NULL,
        text_ar TEXT NOT NULL,
        text_en TEXT NOT NULL
    )
""")
db.execute("CREATE INDEX idx_events_date ON events (month, day)")

with open("events.csv", encoding="utf-8") as file:
    for row in csv.DictReader(file):
        db.execute(
            "INSERT INTO events (month, day, type, year, text_ar, text_en)"
            "VALUES (?, ?, ?, ?, ?, ?)",
            (row["month"], row["day"], row["type"], row["year"],
             row["text_ar"], row["text_en"]),
        )

conn.commit()
print(db.execute("SELECT COUNT (*) FROM events").fetchone()[0], "rows imported")
conn.close()
