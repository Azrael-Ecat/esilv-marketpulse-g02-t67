# Checkpoint C - Ilyasskka

## Student

- Name: Ilyas Kabchi
- GitHub: @Ilyasskka
- Team: g02-t67
- Role: Student 2 - author of the shared market snapshot (TD11)

## Contribution

- TD10: reviewed PR #17 (Bloomberg provider, APPROVED_SAMPLE mode): checked the 42 canonical rows against `bloomberg_reference_expected.json`, the canonical tickers and the `ValueError` cases.
- TD11: branch `feature/market-snapshot-cli`, commit `755ba89`, PR #18 (feat: build shared market snapshot for CLI), approved and merged by Enzo:
  - `build_market_snapshot()` loads `instruments.json`, fetches both series with the same provider mode and returns the shared result;
  - `compute_snapshot(...)` aligns the series with `align_series` and reuses `analytics.py` (no new formula); it raises `ValueError` when there are fewer than 2 common dates;
  - `print_market_snapshot(snapshot)` handles the terminal output; `main()` only calls both, nothing runs at import.
- TD11: reviewed PR #19 (Dash dashboard, Jules): KPI identical to the CLI, theme and benchmark interactions, no provider call and no calculation in Dash.
- TD12: reviewed PR #22 (Checkpoint C evidence, Jules).

## Status

COMPLETE. The application runs in the `APPROVED_SAMPLE` Bloomberg mode, which is the authorized reproducible path. No live Bloomberg connection is simulated.

## Main difficulty

Testing the "fewer than 2 common dates" rule. `build_market_snapshot()` reads the Bloomberg sample itself, so it could not be tested with fictitious data. I split it in two: `build_market_snapshot()` only loads the metadata and fetches the prices, and `compute_snapshot(...)` does the alignment, the check and the calculations. With fictitious series I checked that 0 and 1 common dates raise `ValueError` and that 2 dates return a snapshot with all 10 keys.

## Evidence

- `01_final_market_data.png`: `python src/main.py` with `Bloomberg stage - APPROVED_SAMPLE`, AAPL +6.48 %, SP500 +2.15 %, relative performance +4.33 points
- `02_dash_dashboard.png`: Dash dashboard (port 8050) with instrument, benchmark, lookback, interval, KPI cards and the base 100 chart
- `03_final_pull_request.png`: my PR #18, approved by Enzo and merged
- `04_reproducible_run.png`: fresh clone in `/tmp/mp-ilyas`, new virtual environment, `pip install -r requirements.txt`, `python src/main.py` and `scripts/check_consistency.py` OK