"""Research-only run-scoped evidence, never modifies canonical reports."""
import hashlib
import json
import os
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from audit_stock_radar_accuracy import report

INPUTS = (
    "stock-forecast-learning.json", "stock-direction-forecast.json",
    "stock-market-context.json", "stock-radar-chart-data.json",
    "stock-opportunity-summary.json", "stock-investment-cases-summary.json",
    "stock-entry-plan-summary.json", "stock-forecast-outcomes.jsonl",
)

def hashes(root):
    return {name: hashlib.sha256((root / name).read_bytes()).hexdigest()
            for name in INPUTS}

def capture(root, destination, run_id, calculate=report):
    root = root.resolve(strict=True)
    destination = Path(destination)
    parent = destination.parent.resolve(strict=True)
    if parent == root or root in parent.parents:
        raise ValueError("output must be outside repository")
    if destination.exists() or destination.is_symlink():
        raise FileExistsError("output already exists")
    before = hashes(root)
    commit = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip()
    started = datetime.now(timezone.utc).isoformat()
    result = None
    try:
        result = calculate(root)
        passed = result["data_integrity"]["check_passed"] is True
        status = "computed_pass" if passed else "computed_rejection"
        # Ensure serializability before writing; malformed output is not a pass.
        json.dumps(result, allow_nan=False)
    except Exception as exc:
        result = None
        status = "calculation_exception:" + type(exc).__name__
    after = hashes(root)
    if before != after:
        raise RuntimeError("source bytes changed during calculation")
    envelope = {"schema": "research-direct-audit-evidence-1",
                "run_id": str(run_id), "checkout": commit, "started_at": started,
                "finished_at": datetime.now(timezone.utc).isoformat(),
                "source_sha256": before, "status": status, "report": result,
                "canonical_reports_written": False,
                "timing_utility_proven": False}
    # Exclusive create; no writes to tracked files or existing output aliases.
    with destination.open("x", encoding="utf-8") as f:
        json.dump(envelope, f, ensure_ascii=False, indent=2, allow_nan=False)
        f.write("\n")
    return 0 if status == "computed_pass" else 1

if __name__ == "__main__":
    if len(sys.argv) != 3 or not os.environ.get("GITHUB_RUN_ID"):
        raise SystemExit("require root, fresh outside-repo destination and actual run ID")
    raise SystemExit(capture(Path(sys.argv[1]), Path(sys.argv[2]), os.environ["GITHUB_RUN_ID"]))
