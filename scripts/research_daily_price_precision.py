"""Research-only interval check; not price authentication or an outcome writer."""
from fractions import Fraction


def classify_interval(open_price, close_price, open_error, close_error, band):
    """Inputs are decimal strings; errors are explicit symmetric absolute bounds."""
    try:
        if any(not isinstance(x, str) for x in (open_price, close_price, open_error, close_error, band)):
            return 'unverified'
        o, c, eo, ec, b = map(Fraction, (open_price, close_price, open_error, close_error, band))
        if min(eo, ec, b) < 0 or o <= eo or c <= ec:
            return 'unverified'
        lo = 100 * ((c - ec) / (o + eo) - 1)
        hi = 100 * ((c + ec) / (o - eo) - 1)
        if lo > b:
            return 'up'
        if hi < -b:
            return 'down'
        if lo >= -b and hi <= b:
            return 'flat'
        return 'ambiguous'
    except (ValueError, ZeroDivisionError, TypeError, OverflowError):
        return 'unverified'
