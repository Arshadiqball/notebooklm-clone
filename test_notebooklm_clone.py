import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import notebooklm_clone as m
class T(unittest.TestCase):
    def test_guide(self):
        study = m.Study()
        study.add("bio", "Cells store DNA. DNA copies before division.")
        guide = study.guide("Where is DNA stored?")
        self.assertEqual(guide["source"], "bio")
        self.assertIn("DNA", guide["answer"])
        self.assertEqual(len(guide["questions"]), 1)
    def test_silence(self):
        study = m.Study(); study.add("bio", "Cells store DNA.")
        with self.assertRaises(LookupError):
            study.guide("payroll taxes")
    def test_duplicate(self):
        study = m.Study(); study.add("bio", "Cells store DNA.")
        with self.assertRaises(ValueError):
            study.add("bio", "Other text here.")
