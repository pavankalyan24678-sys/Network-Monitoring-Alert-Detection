import unittest
from monitor import alerts
class AlertTests(unittest.TestCase):
 def test_down(self):
  self.assertEqual(alerts([{"device":"a","interface":"b","status":"down","utilization_pct":"0","errors":"0"}])[0]["alerts"],["LINK_DOWN"])
if __name__=="__main__": unittest.main()
