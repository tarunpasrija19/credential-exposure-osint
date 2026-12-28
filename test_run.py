import unittest
from run import cases, route


class Review(unittest.TestCase):
    def test_fixture(self):
        self.assertEqual([route(r) for r in cases()], [
            "Verify source", "Verify source", "Match identity", "Recovery",
            "Incident response", "Privileged recovery"])

    def test_independent_origin(self):
        self.assertEqual(route(dict(cases()[1], origins="2")), "Recovery")

    def test_reposts_do_not_upgrade_grade(self):
        self.assertEqual(route(dict(cases()[0], origins="50")), "Verify source")

    def test_invalid_input(self):
        for field in (dict(matched="?"), dict(grade=""), dict(origins="0")):
            with self.assertRaises(ValueError):
                route(dict(cases()[0], **field))
