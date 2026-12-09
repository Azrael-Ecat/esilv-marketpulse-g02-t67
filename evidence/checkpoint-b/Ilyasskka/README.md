# Checkpoint B - Ilyasskka

## Student

- Name: Ilyas Kabchi
- GitHub: @Ilyasskka
- Team: g02-t67

## Contribution

- Branch: feature/analytics (TD07, role: Student 2)
- Main commits:
  - 62faa56 - feat(analytics): implement index_by_date
  - 75625cc - feat(analytics): implement calculate_period_return
  - ab63a97 - feat: display market metadata (TD05, PR #3)
- Pull Request: #3 (feat: display market metadata)
- Reviewed Pull Request: #8 (docs: add checkpoint A evidence for Jules594)

## Work completed

- TD05: displayed the `market` field (NASDAQ / US) in `display_market_summary` (PR #3).
- TD07: implemented `index_by_date` (maps each date to its observation, reused by `align_series`) and `calculate_period_return` (`((last / first) - 1) * 100`, closes converted with `float()`, `ValueError` for an empty series or a zero first close). Reviewed PR #11 against the TD07 checklist.
- TD08: validated Jules's Yahoo provider (PR #12): ran it on live data, checked the canonical types (date str, prices float, volume int) and the `SP500` ticker (not `^GSPC`), found `nan` values caused by an incomplete session on 2026-12-08, then verified the fix.

## Main difficulty

Yahoo returned an incomplete last session for AAPL (2026-12-08) with `nan` prices, so the AAPL return, the relative performance and the base 100 all became `nan`. I reported it on PR #12 with the cause and a proposed fix; Jules added `raw.dropna(subset=["Close"])` and I checked that the comparison was correct again (20 aligned sessions, no `nan`).
## Evidence

- 01_pull_request.png
- 02_code_review.png  (review of PR #8: approval with the checks I did)
- 03_yahoo_market_data.png
- 04_instrument_benchmark.png