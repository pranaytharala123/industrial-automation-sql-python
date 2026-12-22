"""Industrial automation SQL reporting example.

Queries a historian/reporting database and exports a daily
production and alarm summary to CSV. Connection details are
read from environment variables - never hard-code credentials.
"""

import csv
import os
import sqlite3
from datetime import date, timedelta


QUERY = """
SELECT equipment_id,
       COUNT(*) AS alarm_count,
       SUM(CASE WHEN priority = 'High' THEN 1 ELSE 0 END) AS high_priority_alarms
FROM alarm_history
WHERE event_time >= ? AND event_time < ?
GROUP BY equipment_id
ORDER BY high_priority_alarms DESC, alarm_count DESC
"""


def export_daily_alarm_report(db_path, output_csv, report_date=None):
    report_date = report_date or date.today()
    start = report_date.isoformat()
    end = (report_date + timedelta(days=1)).isoformat()
    conn = sqlite3.connect(db_path)
    try:
        cursor = conn.execute(QUERY, (start, end))
        rows = cursor.fetchall()
        headers = [column[0] for column in cursor.description]
    finally:
        conn.close()
    with open(output_csv, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(headers)
        writer.writerows(rows)
    return len(rows)


if __name__ == "__main__":
    database = os.environ.get("HISTORIAN_DB", "historian.db")
    output = os.environ.get("REPORT_CSV", "daily_alarm_report.csv")
    count = export_daily_alarm_report(database, output)
    print("Wrote {0} rows to {1}".format(count, output))
