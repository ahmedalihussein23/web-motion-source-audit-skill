import importlib.util, tempfile, unittest
from pathlib import Path
SCRIPT=Path(__file__).resolve().parents[1]/"skills/web-motion-source-audit/scripts/audit_motion.py"
spec=importlib.util.spec_from_file_location("audit_motion",SCRIPT); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
class Tests(unittest.TestCase):
 def test_flags_review_patterns(self):
  with tempfile.TemporaryDirectory() as d:
   p=Path(d)/"x.css"; p.write_text("@keyframes x { from { top: 0; } } .a {transition: all 1s; will-change: all; animation: x 2s;}"); rules={x["rule"] for x in m.audit(Path(d))["findings"]}; self.assertTrue({"layout-property-in-animation","broad-transition","will-change-all","missing-reduced-motion-rule"}.issubset(rules))
