"""Negative controls use synthetic run metadata, never prices or forecasts."""
import unittest
import io
import json
from unittest.mock import patch
from urllib.parse import parse_qs, urlparse
from pathlib import Path
from tempfile import TemporaryDirectory
from audit_stock_schedule_coverage import CRONS, NAME, audit, check_workflow, due, expected, utc, write_new_report, github_runs

ASOF = utc("2026-11-03T15:30:00Z")
START = utc("2026-11-03T12:30:00Z")


def event(when, *, name=NAME, trigger="schedule", result="success"):
    return {"id": int(utc(when).timestamp()), "name": name, "event": trigger, "created_at": when,
            "conclusion": result, "status": "completed"}


class LaunchCoverageNegativeControls(unittest.TestCase):
    def test_exact_bounded_query_counts_all_rows(self):
        row = event("2026-11-03T13:07:00Z")
        with patch("urllib.request.urlopen", return_value=io.BytesIO(json.dumps(
                {"total_count": 1, "workflow_runs": [row]}).encode())) as call:
            self.assertEqual(github_runs(START, ASOF), ([row], True))
            q = parse_qs(urlparse(call.call_args.args[0].full_url).query)
            self.assertEqual(q["created"], ["2026-11-03T12:30:00Z..2026-11-03T15:30:00Z"])
            self.assertEqual(q["event"], ["schedule"])

    def test_exact_bounded_empty_window(self):
        with patch("urllib.request.urlopen", return_value=io.BytesIO(
                b'{"total_count":0,"workflow_runs":[]}')):
            self.assertEqual(github_runs(START, ASOF), ([], True))

    def test_incomplete_or_invalid_bounded_results_fail_closed(self):
        row = event("2026-11-03T13:07:00Z")
        for data in (
            {"total_count": 2, "workflow_runs": [row]},
            {"total_count": 2, "workflow_runs": [row, row]},
            {"total_count": 1, "workflow_runs": [dict(row, event="push")]},
            {"total_count": 1, "workflow_runs": [dict(row, created_at="2026-11-03T15:31:00Z")]},
            {"total_count": 1, "workflow_runs": [dict(row, id=None)]},
            {"total_count": 1000, "workflow_runs": []},
            {"workflow_runs": [row]},
        ):
            with self.subTest(data=data):
                with patch("urllib.request.urlopen", return_value=io.BytesIO(json.dumps(data).encode())):
                    self.assertFalse(github_runs(START, ASOF)[1])

    def test_page_limit_and_changing_count_fail_closed(self):
        first = [dict(event("2026-11-03T13:07:00Z"), id=i+1) for i in range(100)]
        last = [dict(event("2026-11-03T13:17:00Z"), id=101)]
        def response(n, rows):
            return io.BytesIO(json.dumps({"total_count": n, "workflow_runs": rows}).encode())
        with patch("urllib.request.urlopen", return_value=response(101, first)):
            self.assertFalse(github_runs(START, ASOF, max_pages=1)[1])
        with patch("urllib.request.urlopen", side_effect=[response(101, first), response(102, last)]):
            self.assertFalse(github_runs(START, ASOF)[1])
        with patch("urllib.request.urlopen", side_effect=[response(101, first), response(101, last)]):
            self.assertEqual(github_runs(START, ASOF), (first + last, True))

    def test_fixed_window_has_twelve_due_slots(self):
        x = expected(START, ASOF)
        self.assertEqual(len(x), 12)
        self.assertEqual(x[0], "2026-11-03T13:07:00+00:00")
        self.assertEqual(x[-1], "2026-11-03T14:57:00+00:00")

    def test_no_start_is_gap_but_not_dropped_event_proof(self):
        x = audit([], START, ASOF, complete=True)
        self.assertEqual(x["status"], "unobserved_schedule_coverage")
        self.assertEqual(x["unattributed_count_gap"], 12)
        self.assertFalse(x["timing_utility_proven"])

    def test_earlier_delayed_start_does_not_cover_newer_window(self):
        x = audit([event("2026-11-03T11:21:16Z")], START, ASOF, complete=True)
        self.assertEqual(x["observed_schedule_created_count"], 0)
        self.assertEqual(x["latest_created_at"], "2026-11-03T11:21:16+00:00")

    def test_push_manual_and_foreign_workflow_not_counted(self):
        rows = [event("2026-11-03T13:07:00Z", trigger="workflow_dispatch"),
                event("2026-11-03T13:17:00Z", name="Update Stock Decisions")]
        self.assertEqual(audit(rows, START, ASOF, complete=True)["observed_schedule_created_count"], 0)

    def test_same_second_schedule_runs_do_not_crash_sort(self):
        # GitHub created_at has one-second resolution. Distinct runs may tie.
        a = event("2026-11-03T13:17:00Z", result="success")
        b = event("2026-11-03T13:17:00Z", result="failure")
        a["id"], b["id"] = 10001, 10002
        report = audit([b, a], START, ASOF, complete=True)
        self.assertEqual(report["observed_schedule_created_count"], 2)
        self.assertEqual(report["conclusions_in_window"], {"success": 1, "failure": 1})
        self.assertFalse(report["timing_utility_proven"])

    def test_duplicate_id_cannot_manufacture_coverage(self):
        a = event("2026-12-03T00:07:00Z")
        b = dict(a)
        report = audit([a, b], utc("2026-12-03T00:00:00Z"),
                       utc("2026-12-03T00:50:00Z"), complete=True)
        self.assertEqual(report["due_slots_count"], 2)
        self.assertEqual(report["observed_schedule_created_count"], 1)
        self.assertEqual(report["duplicate_run_ids"], [a["id"]])
        self.assertEqual(report["duplicate_run_rows"], 1)
        self.assertEqual(report["status"], "history_incomplete")
        self.assertIsNone(report["unattributed_count_gap"])

    def test_conflicting_duplicate_ids_and_invalid_ids_fail_closed(self):
        a = event("2026-12-03T00:07:00Z")
        b = event("2026-12-03T00:17:00Z")
        b["id"] = a["id"]
        for bad in (None, True, 0, -1, "42"):
            c = dict(a, id=bad)
            report = audit([a, b, c], utc("2026-12-03T00:00:00Z"),
                           utc("2026-12-03T00:50:00Z"), complete=True)
            self.assertEqual(report["status"], "history_incomplete")
            self.assertEqual(report["duplicate_run_rows"], 1)
            self.assertEqual(report["invalid_identity_rows"], 1)
            self.assertIsNone(report["unattributed_count_gap"])

    def test_report_never_overwrites_existing_file_or_alias(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            original = root / "evidence.jsonl"
            original.write_bytes(b"original evidence")
            hard = root / "hard"
            hard.hardlink_to(original)
            sym = root / "sym"
            sym.symlink_to(original)
            dangling = root / "dangling"
            absent = root / "absent"
            dangling.symlink_to(absent)
            for output in (original, hard, sym, dangling):
                with self.assertRaises(FileExistsError):
                    write_new_report(output, "derived")
            self.assertEqual(original.read_bytes(), b"original evidence")
            self.assertFalse(absent.exists())
            fresh = root / "report.json"
            write_new_report(fresh, "derived")
            self.assertEqual(fresh.read_text(), "derived")
            with self.assertRaises(FileExistsError):
                write_new_report(fresh, "replacement")

    def test_failure_still_counts_creation_but_not_success(self):
        rows = [event("2026-11-03T13:30:00Z", result="failure")]
        x = audit(rows, START, ASOF, complete=True)
        self.assertEqual(x["observed_schedule_created_count"], 1)
        self.assertEqual(x["conclusions_in_window"], {"failure": 1})

    def test_after_cutoff_never_backfilled(self):
        rows = [event("2026-11-03T15:31:00Z")]
        self.assertEqual(audit(rows, START, ASOF, complete=True)["observed_schedule_created_count"], 0)

    def test_grace_keeps_recent_due_slots_pending(self):
        self.assertEqual(len(expected(START, ASOF, grace=30)), 12)
        self.assertEqual(len(expected(START, ASOF, grace=0)), 15)

    def test_weekend_without_due_slots_is_not_incident(self):
        a, b = utc("2026-11-01T12:00:00Z"), utc("2026-11-01T16:00:00Z")
        self.assertEqual(audit([], a, b, complete=True)["status"], "no_due_slots")

    def test_incomplete_history_fails_closed(self):
        x = audit([], START, ASOF, complete=False)
        self.assertEqual(x["status"], "history_incomplete")
        self.assertIsNone(x["unattributed_count_gap"])

    def test_equal_run_count_does_not_prove_timely_signals(self):
        rows = [event(f"2026-11-03T13:{m:02d}:05Z") for m in (7, 17, 27, 37, 47, 57)]
        x = audit(rows, utc("2026-11-03T13:00:00Z"),
                  utc("2026-11-03T14:30:00Z"), complete=True)
        self.assertEqual(x["status"], "created_run_count_only")
        self.assertFalse(x["notification_enabled"])

    def test_exact_cron_contract_and_weekdays(self):
        self.assertTrue(due(utc("2026-11-03T13:07:00Z"), CRONS[0]))
        self.assertFalse(due(utc("2026-11-01T13:07:00Z"), CRONS[0]))
        check_workflow("\n".join("    - cron: '" + x + "'" for x in CRONS))
        with self.assertRaisesRegex(ValueError, "cron_changed"):
            check_workflow("    - cron: '* * * * *'")

    def test_bad_timezone_or_unsupported_cron_refused(self):
        with self.assertRaises(ValueError):
            utc("2026-11-03T13:07:00")
        with self.assertRaises(ValueError):
            due(utc("2026-11-03T13:07:00Z"), "* * * * *")


if __name__ == "__main__":
    unittest.main()
