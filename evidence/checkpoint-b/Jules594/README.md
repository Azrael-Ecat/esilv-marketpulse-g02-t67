# Checkpoint B - Jules594

## Student

- Name: Jules Nguyen-Khoa-Man
- GitHub: @Jules594
- Team: g02-t67

## Contribution

- Branch: feature/yahoo-provider (TD08, role: Student 3 - Lead Yahoo)
- Main commits:
  - bd80f30 - chore(deps): add yfinance to requirements
  - 82ada47 - feat(yahoo): add fetch_yahoo_prices canonical provider
  - 4910a02 - feat(yahoo): wire Yahoo provider switch into main
  - 2e48020 - fix(yahoo): skip incomplete sessions without close price
  - bec4ee5 - feat(analytics): implement calculate_base_100 (TD07, feature/analytics)
  - c007b01 - feat(analytics): implement calculate_relative_performance (TD07, feature/analytics)
- Pull Request: #12 (feat: add Yahoo Finance market data provider)
- Reviewed Pull Request: #5 (docs: add executed and scripted 00 notebooks for Azrael-Ecat)

## Work completed

- TD07 (feature/analytics, Student 3): implemented `calculate_base_100`
  (`(close / first_close) * 100.0`, keeps `date` and `ticker`, `ValueError` for an
  empty series or a zero first close) and `calculate_relative_performance`
  (`instrument_return - benchmark_return`).
- TD08 (Lead Yahoo): added `yfinance` to `requirements.txt`, wrote
  `src/providers/yahoo_provider.py` with `fetch_yahoo_prices`, which translates
  `SP500` to `^GSPC` and returns canonical rows (date string, float prices,
  int volume, canonical ticker), then wired a `PROVIDER = "yahoo"` / `"csv"` switch
  into `src/main.py`. `src/analytics.py` was reused without any change.
  Opened PR #12, fixed the issue found by Ilyas, and got it approved and merged.

## Main difficulty

Yahoo sometimes returns an incomplete last session (the current day) with empty
prices. My adapter converted them to `nan`, so the AAPL return, the relative
performance and the base 100 all became `nan`. Ilyas found it while validating
PR #12. I fixed it by adding `raw.dropna(subset=["Close"])` before building the
canonical rows (commit `2e48020`), and the comparison was correct again.
I also had to fix indentation errors in Python while writing the provider.

## Evidence

- 01_pull_request.png
- 02_code_review.png
- 03_yahoo_market_data.png
- 04_instrument_benchmark.png