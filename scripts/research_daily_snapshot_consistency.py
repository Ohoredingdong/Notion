"""Research display check only. Never authenticates prices or authorizes scoring."""
from decimal import Decimal, InvalidOperation
import re
import unittest

KEYS = ("symbol", "session_date", "venue", "currency", "capture_id")


def classify_display_pair(header, row):
    """Compare exact positive decimal strings and explicitly supplied identity."""
    try:
        for key in KEYS:
            h, r = header[key], row[key]
            if not isinstance(h, str) or not h.strip() or h != r:
                return "unverified"
        values = []
        for item in (header, row):
            raw = item["close"]
            if not isinstance(raw, str) or not re.fullmatch(r"[0-9]+(?:\.[0-9]+)?", raw):
                return "unverified"
            value = Decimal(raw)
            if not value.is_finite() or value <= 0:
                return "unverified"
            values.append(value)
        return "display_consistent_only" if values[0] == values[1] else "display_conflict"
    except (KeyError, TypeError, InvalidOperation):
        return "unverified"


class Controls(unittest.TestCase):
    def pair(self, symbol="035420", a="166200", b="165900"):
        # Identity here is a conditional fixture, not authenticated venue evidence.
        base = dict(symbol=symbol, session_date="2026-12-02", venue="XKRX",
                    currency="KRW", capture_id="fixture-20261202")
        return dict(base, close=a), dict(base, close=b)

    def test_observed_naver_disagreement(self):
        self.assertEqual(classify_display_pair(*self.pair()), "display_conflict")

    def test_observed_kospi_agreement_only(self):
        self.assertEqual(classify_display_pair(*self.pair("^KS11", "5348.86", "5348.86")),
                         "display_consistent_only")

    def test_exact_numeric_equality(self):
        self.assertEqual(classify_display_pair(*self.pair(a="1.00", b="1")),
                         "display_consistent_only")

    def test_each_identity_mismatch(self):
        for key in KEYS:
            with self.subTest(key=key):
                a, b = self.pair(a="1", b="1")
                b[key] = "different"
                self.assertEqual(classify_display_pair(a, b), "unverified")

    def test_each_missing_identity(self):
        for key in KEYS:
            with self.subTest(key=key):
                a, b = self.pair(a="1", b="1")
                del b[key]
                self.assertEqual(classify_display_pair(a, b), "unverified")

    def test_invalid_prices(self):
        for price in ("0", "-1", "NaN", "Infinity", "1e3", "1,000", "", 1, None):
            with self.subTest(price=price):
                self.assertEqual(classify_display_pair(*self.pair(a=price, b="1")),
                                 "unverified")

    def test_distinct_snapshots_are_not_a_conflict(self):
        a, b = self.pair()
        b["capture_id"] = "another"
        self.assertEqual(classify_display_pair(a, b), "unverified")


if __name__ == "__main__":
    unittest.main(verbosity=2)
