# MarketPulse - Team G02-T67

MarketPulse compares one instrument with its benchmark over the same period:
**AAPL (Apple Inc.)** against the **S&P 500**, over **1 month** of **daily** data.

ESILV A4 - Python, Git, Linux (MESIFI472326).

## Result

The application answers one question: did AAPL outperform or underperform the S&P 500 over the same dates?

It computes:

- the **period return** of each series: `((last_close / first_close) - 1) * 100`;
- the **relative performance**: `instrument_return - benchmark_return`, in percentage points;
- the **base 100** series: each close divided by the first close, times 100, so both assets start at 100 and can be compared on the same scale.

Terminal output (`python src/main.py`):

```text
=== MarketPulse ===

Market configuration
Provider : Bloomberg stage - APPROVED_SAMPLE
Period   : 1 month
Interval : Daily

Instrument
AAPL - Apple Inc.
Observations : 21
Period return: +6.48%

Benchmark
SP500 - S&P 500
Observations : 21
Period return: +2.15%

Performance comparison
Relative performance: +4.33 percentage points
```

## Architecture

```text
providers -> analytics -> snapshot -> terminal (main.py) / dashboard (dashboard.py)
```

| File | Role |
|---|---|
| `src/providers/bloomberg_provider.py` | loads the approved Bloomberg sample and converts it to canonical rows |
| `src/providers/yahoo_provider.py` | fetches live Yahoo Finance data and converts it to canonical rows |
| `src/analytics.py` | pure functions: date alignment, period return, base 100, relative performance |
| `src/main.py` | `build_market_snapshot()` builds one shared result; the terminal prints it |
| `src/dashboard.py` | Dash dashboard that displays the same snapshot |

The snapshot is built once and reused by the terminal and the dashboard, so both always show the same numbers.

## Installation

Requirements: Python 3 and Git.

```bash
git clone https://github.com/Azrael-Ecat/esilv-marketpulse-g02-t67.git
cd esilv-marketpulse-g02-t67
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

`requirements.txt` only lists the direct dependencies, with the versions tested for this release:

```text
dash==4.5.2
plotly==7.2.0
yfinance==1.8.0
```

## Run

All commands are run from the repository root.

Terminal:

```bash
python src/main.py
```

Dashboard:

```bash
python src/dashboard.py
```

Then open `http://127.0.0.1:8050`. In GitHub Codespaces, use the "Open in Browser" notification or the **PORTS** tab (port 8050). Stop the server with `Ctrl+C`.

## Data provider modes

| Mode | Status |
|---|---|
| `APPROVED_SAMPLE` | **used by the application**. Reads `data/sample/bloomberg_reference_sample.json`, an instructor-approved sample. Reproducible on any machine, no Bloomberg Terminal needed. |
| `LIVE` | **not implemented**. `fetch_bloomberg_prices(..., mode="LIVE")` raises `NotImplementedError`. |

Why LIVE is not available: the Bloomberg Terminal is reached through Splashtop, which gives access to a remote Windows computer. It does not provide a Bloomberg Python API (`blpapi`) usable from Codespaces. The application never simulates a live connection.

Field mapping between the Bloomberg format and the MarketPulse rows: [docs/BLOOMBERG_FIELD_MAPPING.md](docs/BLOOMBERG_FIELD_MAPPING.md).

## Validation

Consistency check between the terminal and the dashboard:

```bash
python scripts/check_consistency.py
```

It builds one snapshot and checks that:

- both base 100 series have exactly the same dates;
- both base 100 series start at 100;
- `instrument_return - benchmark_return` equals `relative_performance` (with a float tolerance);
- the two curves of the dashboard chart have the same values as the snapshot.

Expected output: `CLI/Dash consistency: OK`.

Clean environment test: the release branch was cloned into a new folder, installed in a new virtual environment from `requirements.txt` only, then `python src/main.py` and `python src/dashboard.py` were run successfully.

## Contributions

| Member | Main contributions |
|---|---|
| Enzo Catheline (@Azrael-Ecat) | team baseline (#1), provider label (#2), analytics module stubs, `align_series` and terminal integration (#11), Bloomberg field mapping (#16), Bloomberg provider (#17), release (TD12); reviews of #3, #4, #6, #12, #14, #15, #18; integration and merges |
| Ilyas kabchi (@Ilyasskka) | market metadata (#3), `index_by_date` and `calculate_period_return` (#11), shared market snapshot (#18); reviews of #1, #2, #7, #8, #10, #11, #17, #19 |
| Jules Nguyen-Khoa-Man (@Jules594) | How to run and TEAM.md (#7), `calculate_base_100` and `calculate_relative_performance` (#11), Yahoo Finance provider (#12), Dash dashboard (#19); reviews of #5, #9, #13, #16, #20 |

## Known limitations

- The application uses the `APPROVED_SAMPLE` Bloomberg mode. The values are teaching data, not certified market data.
- The Bloomberg `LIVE` mode is not implemented.
- The Yahoo Finance provider is still in the code, but the snapshot currently uses the Bloomberg provider: Yahoo cannot be selected from `main.py`.
- The Bloomberg provider does not sort the rows by date: it relies on the approved sample being already in chronological order.