import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent/"src"))
from historian import connect, ingest_csv, export_summary
base=Path(__file__).parent
con=connect(base/"historian.db"); con.execute("DELETE FROM alarm_events")
print("ingested",ingest_csv(con,base/"data/sample_events.csv"),"events")
for row in export_summary(con,base/"daily_summary.csv"): print(row)
