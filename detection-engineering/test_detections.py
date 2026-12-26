"""Offline ECS-shaped synthetic detection checks; not an Elastic engine test."""
import unittest

def detect(event):
    process = event.get("process", {})
    parent = process.get("parent", {})
    name = process.get("name", "").lower()
    args = [str(a).lower() for a in process.get("args", [])]
    if event.get("event", {}).get("category") != ["process"]:
        return set()
    hits = set()
    if name in {"powershell.exe", "pwsh.exe"} and any(a in {"-enc", "-encodedcommand"} for a in args):
        hits.add("encoded-powershell")
    if name in {"cmd.exe", "powershell.exe", "pwsh.exe"} and parent.get("name", "").lower() in {"winword.exe", "excel.exe", "outlook.exe"}:
        hits.add("office-shell")
    return hits

class DetectionTests(unittest.TestCase):
    def test_encoded(self):
        self.assertEqual(detect({"event":{"category":["process"]},"process":{"name":"PowerShell.exe","args":["-enc","SYNTHETIC"]}}), {"encoded-powershell"})
    def test_office(self):
        self.assertEqual(detect({"event":{"category":["process"]},"process":{"name":"cmd.exe","parent":{"name":"WINWORD.EXE"}}}), {"office-shell"})
    def test_benign(self):
        self.assertEqual(detect({"event":{"category":["process"]},"process":{"name":"powershell.exe","args":["-NoProfile"]}}), set())
    def test_wrong_category(self):
        self.assertEqual(detect({"event":{"category":["file"]},"process":{"name":"powershell.exe","args":["-enc"]}}), set())
    def test_overlap(self):
        self.assertEqual(detect({"event":{"category":["process"]},"process":{"name":"powershell.exe","args":["-EncodedCommand"],"parent":{"name":"excel.exe"}}}), {"encoded-powershell","office-shell"})
    def test_missing(self):
        self.assertEqual(detect({}), set())

if __name__ == "__main__":
    unittest.main(verbosity=2)
