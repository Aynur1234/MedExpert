"""interface.py üçün testlər (Fidan). İşə salmaq: python -m unittest discover tests"""
import os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from interface import normalize, parse_free_text, validate_symptoms


class TestInterface(unittest.TestCase):
    def test_normalize(self):
        self.assertEqual(normalize("  İshal  "), "ishal")
        self.assertEqual(normalize("QIZDIRMA"), "qızdırma")

    def test_parse_free_text(self):
        self.assertEqual(parse_free_text("baş ağrısı, ; öskürək"), ["baş ağrısı", "öskürək"])

    def test_empty_input(self):
        valid, errors, _ = validate_symptoms([], "")
        self.assertEqual(valid, [])
        self.assertTrue(errors)

    def test_valid_and_duplicates(self):
        valid, errors, _ = validate_symptoms(["öskürək", "qızdırma"], "Öskürək")
        self.assertEqual(valid, ["qızdırma", "öskürək"])
        self.assertFalse(errors)

    def test_unknown_with_hint(self):
        _, errors, _ = validate_symptoms(["öskürək"], "qizdirma")
        self.assertTrue(errors)

    def test_single_symptom_warning(self):
        valid, errors, warnings = validate_symptoms(["öskürək"])
        self.assertEqual(valid, ["öskürək"])
        self.assertFalse(errors)
        self.assertTrue(warnings)


if __name__ == "__main__":
    unittest.main()
