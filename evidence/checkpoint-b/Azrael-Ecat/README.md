# Checkpoint B - Azrael-Ecat

## Student

- Name: Enzo Catheline
- GitHub: @Azrael-Ecat
- Team: g02-t67

## Contribution

- Branch: feature/analytics (TD07, role: Lead / Integrator)
- Main commits:
  - 5e04bd0 - chore(analytics): add function stubs for TD07
  - 561043d - feat(analytics): implement align_series
  - 084eb4c - feat(analytics): wire comparison output into main
- Pull Request: #11 (feat: add core quantitative analytics module)
- Reviewed Pull Request: #12 (feat: add Yahoo Finance market data provider)

## Work completed

Created the analytics module stubs, implemented `align_series`
(keeps only the dates common to the instrument and the benchmark, sorted by date)
and wired the comparison block into `src/main.py`.
Reviewed the Yahoo provider (TD08), tested it on live data, then merged it
after the fix for incomplete sessions.

## Main difficulty

`ModuleNotFoundError: No module named 'src'` when running `python src/main.py`:
fixed by adding the project root to `sys.path` in `src/main.py`.

## Evidence

- 01_pull_request.png
- 02_code_review.png
- 03_yahoo_market_data.png
- 04_instrument_benchmark.png