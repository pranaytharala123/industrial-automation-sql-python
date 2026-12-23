# Industrial Automation SQL + Python

This is a small historian reporting example. Alarm events from a CSV file are loaded into SQLite, then SQL is used to group them by equipment and alarm and calculate downtime minutes.

I mainly use this type of report to compare alarm counts before and after a logic change.

## Run

```bash
python3 run_demo.py
python3 -m unittest discover -s tests -v
```

Output file: `daily_summary.csv`

Files:
- `src/historian.py` - table creation, CSV loading and summary query
- `data/sample_events.csv` - sample alarm data
- `tests/test_historian.py` - basic test for the summary

TODO: add date filter and weekly report.
## Evidence

- `evidence/alarm-summary-chart.png`
- `evidence/test-record.md`
- `evidence/test-results.txt`
