import unittest
from investigate import load, alerts

class Case(unittest.TestCase):
    def setUp(self):
        self.rows = load()

    def test_unordered(self):
        result, = alerts(self.rows[::-1])
        self.assertEqual((result["prior_failures"], result["subsequent_bytes"]), (3,1800000000))

    def test_other_session(self):
        self.rows[-2]["session"] = "C"
        self.assertFalse(list(alerts(self.rows)))

    def test_other_user(self):
        self.rows[-1]["user"] = "someone"
        self.assertEqual(next(alerts(self.rows))["subsequent_bytes"],0)

    def test_expiry(self):
        self.rows[-2]["utc"] = "2026-12-01T09:24:01Z"
        self.assertFalse(list(alerts(self.rows)))
