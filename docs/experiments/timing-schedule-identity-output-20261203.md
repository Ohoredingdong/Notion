# Schedule coverage identity and output safety — 2026-12-03

Preregistered in PR #106 comment 7368622726 before synthetic reproduction. Base schedule research head 585884c60df2426e17b8f497812ee794fc32a78d; current observed main ca70bbfdd6182afb021c321d499560d2f83f355b. This branch only; no model trial or production modification.

RED: two identical copies of one scheduled run ID were counted as two launches and returned created_run_count_only for two due slots. The old Path.write_text output operation also replaced a temporary original-evidence fixture. These are reproducible synthetic research-auditor defects, not evidence of corrupted real ledger or actual duplicate API rows. Existing same-second distinct-ID test remains.

Patch: validate unique positive integer run IDs, expose duplicates/invalid identities, fail closed on completeness if identities cannot be trusted, preserve distinct observed rows for diagnostics only. Output exclusively creates a new file and rejects existing paths, hardlinks, symlinks and dangling symlinks. No forecast thresholds, source records, market data, or workflow scheduling changed. No change to the fixed 30-minute grace or interpretation of launch coverage.

Test budget: existing 13 tests plus three new negative controls, one bounded engineering patch. Existing read-only workflow must actually complete before any integration; test/commit existence is not proof of forecasting skill. The observed Dec 3 bounded API list contains 46 runs and no forecast/news starts; no duplicate identity problem observed there. No candidate training or new performance claim. timing_utility=not_proven.
