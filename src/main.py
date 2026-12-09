from pathlib import Path
import csv
import json
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.analytics import (
    align_series,
    calculate_period_return,
    calculate_base_100,
    calculate_relative_performance,
)
from src.providers.yahoo_provider import fetch_yahoo_prices
from src.providers.bloomberg_provider import fetch_bloomberg_prices

DATA_DIR = Path("data/sample")

# These starter values mirror config/settings.yml.
# settings.yml is a human-readable configuration contract in the CORE.
# Parsing YAML is optional and is not required by the 18-hour lab sequence.
LOOKBACK_LABEL = "1 month"
INTERVAL_LABEL = "Daily"
PROVIDER_LABEL = "Bloomberg stage - APPROVED_SAMPLE"


def get_first_date(prices):
    return prices[0]["date"]

def get_last_date(prices):
    return prices[-1]["date"]
    
def load_instruments():
    with open(DATA_DIR / "instruments.json", encoding="utf-8") as file:
        return json.load(file)


def load_prices():
    with open(DATA_DIR / "prices.csv", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def filter_prices(prices, ticker):
    return [row for row in prices if row["ticker"] == ticker]


def get_first_close(prices):
    return float(prices[0]["close"])


def get_last_close(prices):
    return float(prices[-1]["close"])


def display_market_summary(asset, prices, show_currency=True):
    ticker = asset["ticker"]
    name = asset["name"]

    first_close = get_first_close(prices)
    last_close = get_last_close(prices)

    currency = f" {asset['currency']}" if show_currency else ""

    print(f"{ticker} - {name}")
    print(f"Market       : {asset['market']}")
    print(f"Observations : {len(prices)}")
    print(f"First date   : {get_first_date(prices)}")
    print(f"Last date    : {get_last_date(prices)}")
    print(f"First close  : {first_close:.2f}{currency}")
    print(f"Last close   : {last_close:.2f}{currency}")


def compute_snapshot(instrument, benchmark, instrument_prices, benchmark_prices, provider):
    """Align both series and build the shared snapshot with analytics.py."""
    aligned_instrument, aligned_benchmark = align_series(
        instrument_prices, benchmark_prices
    )

    if len(aligned_instrument) < 2:
        raise ValueError("At least 2 common dates are required to compare the series.")

    instrument_return = calculate_period_return(aligned_instrument)
    benchmark_return = calculate_period_return(aligned_benchmark)
    relative_performance = calculate_relative_performance(
        instrument_return, benchmark_return
    )

    return {
        "provider": provider,
        "lookback": LOOKBACK_LABEL,
        "interval": INTERVAL_LABEL,
        "instrument": {
            "ticker": instrument["ticker"],
            "name": instrument["name"],
            "currency": instrument.get("currency", "USD"),
        },
        "benchmark": {
            "ticker": benchmark["ticker"],
            "name": benchmark["name"],
        },
        "instrument_return": instrument_return,
        "benchmark_return": benchmark_return,
        "relative_performance": relative_performance,
        "instrument_base_100": calculate_base_100(aligned_instrument),
        "benchmark_base_100": calculate_base_100(aligned_benchmark),
    }


def build_market_snapshot(provider_mode="APPROVED_SAMPLE"):
    """Load metadata, fetch both series with the same mode, return the snapshot."""
    instruments = load_instruments()
    instrument = instruments["instrument"]
    benchmark = instruments["benchmark"]

    instrument_prices = fetch_bloomberg_prices(instrument["ticker"], mode=provider_mode)
    benchmark_prices = fetch_bloomberg_prices(benchmark["ticker"], mode=provider_mode)

    return compute_snapshot(
        instrument, benchmark, instrument_prices, benchmark_prices, PROVIDER_LABEL
    )


def print_market_snapshot(snapshot):
    """Terminal output only: reads the snapshot keys, no calculation."""
    inst = snapshot["instrument"]
    bm = snapshot["benchmark"]

    print("=== MarketPulse ===")
    print()
    print("Market configuration")
    print(f"Provider : {snapshot['provider']}")
    print(f"Period   : {snapshot['lookback']}")
    print(f"Interval : {snapshot['interval']}")
    print()
    print("Instrument")
    print(f"{inst['ticker']} - {inst['name']}")
    print(f"Observations : {len(snapshot['instrument_base_100'])}")
    print(f"Period return: {snapshot['instrument_return']:+.2f}%")
    print()
    print("Benchmark")
    print(f"{bm['ticker']} - {bm['name']}")
    print(f"Observations : {len(snapshot['benchmark_base_100'])}")
    print(f"Period return: {snapshot['benchmark_return']:+.2f}%")
    print()
    print("Performance comparison")
    print(f"Relative performance: {snapshot['relative_performance']:+.2f} percentage points")


def main():
    snapshot = build_market_snapshot()
    print_market_snapshot(snapshot)


if __name__ == "__main__":
    main()