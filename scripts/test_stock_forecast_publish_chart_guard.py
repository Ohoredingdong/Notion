"""Research-only regression for the publisher's unchanged fail-closed guard."""
import ast
import unittest
from pathlib import Path

source = (Path(__file__).parent / 'publish_stock_forecasts.py').read_text()
tree = ast.parse(source)
guard = next(node for node in tree.body if isinstance(node, ast.FunctionDef)
             and node.name == 'require_accuracy_audit')
namespace = {}
exec(compile(ast.Module(body=[guard], type_ignores=[]), '<actual guard>', 'exec'), namespace)
require_accuracy_audit = namespace['require_accuracy_audit']

def audit(ok=False, errors=None, rows=None):
    return {'data_integrity': {'check_passed': ok, 'errors': errors or []},
            'chart_integrity': {'invalid_series': rows or []}}

CHART = 'Invalid stored daily price series'

class GuardTests(unittest.TestCase):
    def test_success(self):
        self.assertIsNone(require_accuracy_audit(audit(ok=True)))

    def test_other_error(self):
        with self.assertRaisesRegex(RuntimeError, '^forecast_bundle_accuracy_audit_failed: bad ledger$'):
            require_accuracy_audit(audit(errors=['bad ledger']))

    def test_actual_missing_bars_shape(self):
        with self.assertRaisesRegex(RuntimeError, '471800: missing bars'):
            require_accuracy_audit(audit(errors=[CHART], rows=[{'symbol':'471800','issue':'missing bars'}]))

    def test_multiple_errors_preserved(self):
        with self.assertRaisesRegex(RuntimeError, 'bad ledger; Invalid stored daily price series'):
            require_accuracy_audit(audit(errors=['bad ledger', CHART], rows=[{'symbol':'^KS11','issue':'negative volume'}]))

    def test_unsafe_details_omitted(self):
        rows = [{'symbol':'bad\nline','issue':'missing bars'},
                {'symbol':'AAPL','issue':'unrecognized diagnostic'}]
        with self.assertRaisesRegex(RuntimeError, '^forecast_bundle_accuracy_audit_failed: Invalid stored daily price series$'):
            require_accuracy_audit(audit(errors=[CHART], rows=rows))

    def test_bounded(self):
        rows = [{'symbol':str(i), 'issue':'missing bars'} for i in range(25)]
        with self.assertRaises(RuntimeError) as cm:
            require_accuracy_audit(audit(errors=[CHART], rows=rows))
        self.assertIn('5 additional chart issues', str(cm.exception))
        self.assertNotIn('24: missing bars', str(cm.exception))

if __name__ == '__main__':
    unittest.main()
