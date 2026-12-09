"""Check that the CLI snapshot and Dash chart use consistent data."""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from math import isclose

from src.main import build_market_snapshot
from src.dashboard import create_base_100_figure


def main():
    snapshot = build_market_snapshot()

    instrument_series = snapshot["instrument_base_100"]
    benchmark_series = snapshot["benchmark_base_100"]

    instrument_dates = [row["date"] for row in instrument_series]
    benchmark_dates = [row["date"] for row in benchmark_series]
    assert instrument_dates == benchmark_dates, "Instrument and benchmark dates differ"

    assert isclose(instrument_series[0]["value"], 100.0)
    assert isclose(benchmark_series[0]["value"], 100.0)

    assert isclose(
        snapshot["instrument_return"] - snapshot["benchmark_return"],
        snapshot["relative_performance"],
        abs_tol=1e-9,
    ), "Relative performance does not match the return difference"

    fig = create_base_100_figure(snapshot)
    assert len(fig.data) == 2, "Expected exactly two chart curves"

    assert list(fig.data[0].y) == [
        row["value"] for row in instrument_series
    ], "Instrument chart values differ from the snapshot"

    assert list(fig.data[1].y) == [
        row["value"] for row in benchmark_series
    ], "Benchmark chart values differ from the snapshot"

    print("CLI/Dash consistency: OK")


if __name__ == "__main__":
    main()