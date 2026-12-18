import unittest
from guardian import evaluate
def report(h=990,t=990,lan=True,overlay=True,ok=True,integrity=True):
    return {"heartbeat":{"at":h,"healthy":ok},"transport":{"at":t,"lan":lan,"overlay":overlay},"integrity":{"at":990,"ok":integrity}}
class Tests(unittest.TestCase):
    def test_healthy(self):self.assertEqual(evaluate(report(),1000)["status"],"NO_CURRENT_ANOMALY")
    def test_stale(self):self.assertEqual(evaluate(report(h=800),1000)["node_state"],"TELEMETRY_LOSS")
    def test_sleep(self):self.assertEqual(evaluate(report(h=800,lan=False,overlay=False),1000)["node_state"],"UNREACHABLE_OR_ASLEEP")
    def test_conflict(self):self.assertEqual(evaluate(report(lan=False,overlay=False),1000)["node_state"],"HEARTBEAT_TRANSPORT_CONFLICT")
    def test_partial(self):self.assertEqual(evaluate(report(overlay=False),1000)["node_state"],"PARTIAL_TRANSPORT")
    def test_degraded(self):self.assertEqual(evaluate(report(ok=False),1000)["node_state"],"REPORTED_DEGRADED")
    def test_future(self):self.assertEqual(evaluate(report(t=1100),1000)["node_state"],"TRANSPORT_UNKNOWN")
    def test_integrity(self):self.assertEqual(evaluate(report(integrity=False),1000)["status"],"REVIEW_REQUIRED")
    def test_distinct(self):
        r=evaluate(report(h=800,lan=False,overlay=False),1000)
        self.assertEqual(evaluate(report(h=800,lan=False,overlay=False),1001,r)["distinct_samples"],1)
        n=evaluate(report(h=800,t=1000,lan=False,overlay=False),1001,r)
        self.assertEqual(n["distinct_samples"],2);self.assertFalse(n["physical_failure_confirmed"])
    def test_never_act(self):self.assertFalse(evaluate({},1000)["automatic_actions"])
