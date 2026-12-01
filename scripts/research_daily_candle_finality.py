"""Isolated research guard; no production imports, network or ledger writes."""
from datetime import datetime
import unittest


def stamp(value):
    if not isinstance(value, str):
        raise ValueError('missing_time')
    t = datetime.fromisoformat(value.replace('Z', '+00:00'))
    if t.tzinfo is None or t.utcoffset() is None:
        raise ValueError('naive_time')
    return t


def eligible(evidence, target, venue, cutoff):
    """Check metadata consistency, not authenticity; never infer finality."""
    try:
        start, end = (stamp(target[k]) for k in ('start', 'end'))
        seen, receipt = (stamp(evidence[k]) for k in ('observed_at', 'received_at'))
        return (bool(venue) and evidence['venue'] == venue
                and evidence['final'] is True
                and stamp(evidence['start']) == start
                and stamp(evidence['end']) == end
                and start < end <= seen <= receipt <= stamp(cutoff))
    except (KeyError, TypeError, ValueError, OverflowError):
        return False


class Controls(unittest.TestCase):
    target = {'start': '2026-12-01T00:00:00Z', 'end': '2026-12-01T06:30:00Z'}
    cutoff = '2026-12-01T09:22:42Z'
    fixture = dict(target, venue='XKRX', final=True,
                   observed_at='2026-12-01T06:30:00Z',
                   received_at='2026-12-01T07:00:00Z')

    def check(self, **changes):
        return eligible(dict(self.fixture, **changes), self.target, 'XKRX', self.cutoff)

    def test_positive_metadata_only(self):
        self.assertTrue(self.check())

    def test_preclose_snapshot_received_after_close(self):
        self.assertFalse(self.check(observed_at='2026-12-01T00:27:00Z'))
        self.assertFalse(self.check(final=False))

    def test_missing_and_naive_observation(self):
        e = dict(self.fixture)
        del e['observed_at']
        self.assertFalse(eligible(e, self.target, 'XKRX', self.cutoff))
        self.assertFalse(self.check(observed_at='2026-12-01T06:30:00'))

    def test_wrong_venue_or_boundaries(self):
        self.assertFalse(self.check(venue='NXT'))
        self.assertFalse(self.check(end='2026-12-01T06:29:00Z'))
        self.assertFalse(self.check(start='2026-12-01T00:01:00Z'))

    def test_future_and_impossible_receipt(self):
        self.assertFalse(self.check(received_at='2026-12-01T06:29:59Z'))
        self.assertFalse(self.check(received_at='2026-12-01T09:22:43Z'))

    def test_finality_requires_boolean(self):
        self.assertFalse(self.check(final='true'))
        self.assertFalse(self.check(final=None))

    def test_fixed_band_sensitivity_not_an_outcome(self):
        band = 1.6595150256109557
        self.assertLess(100 * (190400 / 194100 - 1), -band)
        self.assertLess(abs(100 * (193200 / 194100 - 1)), band)


if __name__ == '__main__':
    unittest.main(verbosity=2)
