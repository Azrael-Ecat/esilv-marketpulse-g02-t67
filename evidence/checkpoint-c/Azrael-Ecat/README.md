# Checkpoint C - Azrael-Ecat

## Student

- Name: Enzo Catheline
- GitHub: @Azrael-Ecat
- Team: g02-t67
- Role: integrator (merges after approval) and release author

## Contribution

- TD09: branch `feature/bloomberg-field-mapping`, commit `dcd7097`, PR #16
  (Bloomberg field mapping document, approved by Jules)
- TD10: branch `feature/bloomberg-provider`, commit `871edcc`, PR #17
  (Bloomberg provider in APPROVED_SAMPLE mode with `validate_reference_series`, approved by Ilyas)
- TD12: branch `feature/release-and-evidence`, PR #20, approved by Jules:
  - `86b324f` - pinned direct dependencies
  - `efb6244` - CLI / Dash consistency check
  - `e988fc0`, `0419deb` - final README
- Reviewed Pull Request: #18 (shared market snapshot, Ilyas)
- Merged as integrator: #18 (snapshot), #19 (dashboard), #20 (release)

## Status

COMPLETE. The application runs in the `APPROVED_SAMPLE` Bloomberg mode,
which is the authorized reproducible path. The `LIVE` mode is not implemented
and no live connection is simulated.

## Main difficulty

Making the release reproducible. At first, `requirements.txt` only listed package
names without versions, so another user could install different versions and get
a different behaviour. I checked which libraries are really imported in `src/`
(`grep -rhE "^(from|import) " src | sort -u`): only dash, plotly and yfinance are
external, the others (csv, json, pathlib, sys) come with Python. I pinned the
versions I had tested (`pip show`), then I proved it works by cloning the branch
into a new folder, creating an empty virtual environment and installing only from
`requirements.txt` before running `src/main.py` and `src/dashboard.py`.

## Evidence

- 01_final_market_data.png
- 02_dash_dashboard.png
- 03_final_pull_request.png
- 04_reproducible_run.png