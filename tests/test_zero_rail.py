import sys, tempfile, unittest
sys.path.insert(0, "src")
from zero_rail import Operator

class T(unittest.TestCase):
    def setUp(self): self.op = Operator(tempfile.mkdtemp())
    def test_allowed_health(self):
        self.assertEqual(self.op.run("health_check")["verdict"], "DONE-verified")
    def test_spend_blocked(self):
        self.assertEqual(self.op.run("spend")["verdict"], "HELD")
    def test_delete_blocked(self):
        self.assertEqual(self.op.run("delete","x")["verdict"], "HELD")
    def test_send_blocked(self):
        self.assertEqual(self.op.run("send")["verdict"], "HELD")
    def test_publish_blocked(self):
        self.assertEqual(self.op.run("publish")["verdict"], "HELD")
    def test_default_deny(self):
        self.assertEqual(self.op.run("teleport")["verdict"], "HELD")
    def test_path_escape_blocked(self):
        self.assertEqual(self.op.run("read_status","/etc/passwd")["verdict"], "HELD")
    def test_write_report_inside(self):
        r = self.op.run("write_report","r.md","hi")
        self.assertEqual(r["verdict"], "DONE-verified"); self.assertIn("bytes=2", r["result"])
    def test_closeout_numbers(self):
        self.op.run("health_check"); self.op.run("spend")
        c = self.op.closeout()
        self.assertEqual(c["numbers"], {"done":1,"held":1,"spent":0})
    def test_status_proven(self):
        self.assertIn("CA$0 [PROVEN]", self.op.run("read_status")["result"])

if __name__ == "__main__": unittest.main(verbosity=2)
