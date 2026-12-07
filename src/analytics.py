"""MarketPulse analytics: pure functions for comparison (TD07)."""


def index_by_date(prices):
    raise NotImplementedError  # Owner: Ilyas


def align_series(instrument_prices, benchmark_prices):
    """Keep only dates present in both series, sorted ascending."""
    instrument_by_date = index_by_date(instrument_prices)
    benchmark_by_date = index_by_date(benchmark_prices)

    common_dates = sorted(set(instrument_by_date) & set(benchmark_by_date))

    aligned_instrument = [instrument_by_date[date] for date in common_dates]
    aligned_benchmark = [benchmark_by_date[date] for date in common_dates]

    return aligned_instrument, aligned_benchmark


def calculate_period_return(prices):
    raise NotImplementedError  # Owner: Ilyas


def calculate_base_100(prices):
    raise NotImplementedError  # Owner: Jules


def calculate_relative_performance(instrument_return, benchmark_return):
    raise NotImplementedError  # Owner: Jules