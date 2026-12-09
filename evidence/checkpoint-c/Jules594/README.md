# Checkpoint C - Jules594

## Student

- Name: Jules Nguyen-Khoa-Man
- GitHub: @Jules594
- Team: g02-t67
- Role: Student 3 - Lead Dash (TD11)

## Contribution

- Branch: feature/dash-dashboard (TD11)
- Main commits:
  - b381f92 - feat(dashboard): add base 100 figure, header and KPI cards
  - bf0da03 - feat(dashboard): add interactive market view
- Pull Request: #19 (feat(dashboard): add interactive market view), approved by Ilyas, merged by Enzo
- Reviewed Pull Request: #20 (chore(release): finalize MarketPulse release, Enzo)

## Work completed

- Added `dash` and `plotly` to `requirements.txt`.
- Wrote `src/dashboard.py` from notebook 05: `THEMES`, `create_base_100_figure()`
  (with a `show_benchmark` option), `render_header()`, `render_kpis()`, `create_app()`
  and `main()`. The snapshot is built once and the dashboard only reads it
  (no provider call, no return calculation).
- Workshop: 4th KPI card "Observed period" (number of common dates, first → last date).
- Required work: "Benchmark" checklist, checked by default, wired to the callback.
- Tests: 4 theme clicks, the 4 theme × benchmark combinations (KPI cards unchanged),
  and `import src.dashboard` does not start the server.

## Main difficulty

The theme button was inside the header, which the callback rebuilds on every click,
so it had to be moved outside the header. Then the "Benchmark" label was unreadable:
Dash 4 sets its own label color, so I added `labelStyle` and an 8th callback output
to change the label color with the theme.

## Status

COMPLETE. The application runs in the `APPROVED_SAMPLE` Bloomberg mode.

## Evidence

- 01_final_market_data.png
- 02_dash_dashboard.png
- 03_final_pull_request.png
- 04_reproducible_run.png