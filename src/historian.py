"""SQLite historian ingest and reporting example."""
import csv, sqlite3
from pathlib import Path

SCHEMA="""
CREATE TABLE IF NOT EXISTS alarm_events(
 id INTEGER PRIMARY KEY, equipment TEXT, alarm TEXT,
 active_at TEXT, cleared_at TEXT, quality TEXT);
"""

def connect(path):
    con=sqlite3.connect(path); con.executescript(SCHEMA); return con

def ingest_csv(con,csv_path):
    rows=list(csv.DictReader(open(csv_path)))
    con.executemany("INSERT INTO alarm_events(equipment,alarm,active_at,cleared_at,quality) VALUES(?,?,?,?,?)",
      [(r["equipment"],r["alarm"],r["active_at"],r["cleared_at"],r["quality"]) for r in rows])
    con.commit(); return len(rows)

def summary(con):
    return con.execute("""
      SELECT equipment, alarm, COUNT(*) AS alarm_count,
      ROUND(SUM((julianday(cleared_at)-julianday(active_at))*1440),1) AS downtime_minutes
      FROM alarm_events WHERE quality='Good'
      GROUP BY equipment, alarm ORDER BY downtime_minutes DESC
    """).fetchall()

def export_summary(con,out_csv):
    rows=summary(con)
    with open(out_csv,"w",newline="") as f:
        w=csv.writer(f); w.writerow(["equipment","alarm","alarm_count","downtime_minutes"]); w.writerows(rows)
    return rows
