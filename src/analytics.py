"""MarketPulse analytics: pure functions for comparison (TD07)."""


def index_by_date(prices):
    by_date = {}
    for row in prices:
        by_date[row["date"]] = row
    return by_date


def align_series(instrument_prices, benchmark_prices):
    """Keep only dates present in both series, sorted ascending."""
    instrument_by_date = index_by_date(instrument_prices)
    benchmark_by_date = index_by_date(benchmark_prices)

    common_dates = sorted(set(instrument_by_date) & set(benchmark_by_date))

    aligned_instrument = [instrument_by_date[date] for date in common_dates]
    aligned_benchmark = [benchmark_by_date[date] for date in common_dates]

    return aligned_instrument, aligned_benchmark


def calculate_period_return(prices):
    if not prices:
        raise ValueError("liste de prix vide")

    first_close = float(prices[0]["close"])
    last_close = float(prices[-1]["close"])

    if first_close == 0:
        raise ValueError("le premier cours de clôture ne peut pas être zéro")

    return ((last_close / first_close) - 1.0) * 100.0

def calculate_base_100(prices):
    """Return each closing price as an index based on 100."""
    if not prices:
        raise ValueError("prices must not be empty")

    first_close = float(prices[0]["close"])
    if first_close == 0:
        raise ValueError("the first closing price must not be zero")

    result = []
    for row in prices:
        value = (float(row["close"]) / first_close) * 100.0
        result.append({
            "date": row["date"],
            "ticker": row["ticker"],
            "value": value,
        })

    return result


def calculate_relative_performance(instrument_return, benchmark_return):
    return instrument_return - benchmark_return