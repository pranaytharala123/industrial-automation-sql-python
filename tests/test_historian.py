import sys,tempfile,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parents[1]/"src"))
from historian import connect,ingest_csv,summary
class Tests(unittest.TestCase):
 def test_summary_excludes_bad_quality(self):
  with tempfile.TemporaryDirectory() as d:
   con=connect(Path(d)/"h.db"); ingest_csv(con,Path(__file__).parents[1]/"data/sample_events.csv")
   rows=summary(con); self.assertEqual(rows[0],("Reactor","High Temperature",2,18.0)); self.assertEqual(len(rows),2)
if __name__=="__main__": unittest.main()
