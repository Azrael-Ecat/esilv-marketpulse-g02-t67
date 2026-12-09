"""MarketPulse Yahoo Finance provider: returns canonical observation rows (TD08)."""

import yfinance as yf

CANONICAL_TO_YAHOO = {
    "AAPL": "AAPL",
    "SP500": "^GSPC",
}


def fetch_yahoo_prices(canonical_ticker, lookback="1mo", interval="1d"):
    """Fetch Yahoo Finance prices and return canonical rows sorted by date."""
    if canonical_ticker not in CANONICAL_TO_YAHOO:
        raise ValueError(f"Ticker canonique inconnu : {canonical_ticker}")

    yahoo_ticker = CANONICAL_TO_YAHOO[canonical_ticker]
    raw = yf.Ticker(yahoo_ticker).history(
        period=lookback,
        interval=interval,
    )
    raw = raw.dropna(subset=["Close"])
    if raw.empty:
        raise ValueError(f"Aucune donnée Yahoo Finance pour {canonical_ticker}")

    rows = []
    for timestamp, row in raw.iterrows():
        rows.append({
            "date": timestamp.strftime("%Y-%m-%d"),
            "ticker": canonical_ticker,
            "open": float(row["Open"]),
            "high": float(row["High"]),
            "low": float(row["Low"]),
            "close": float(row["Close"]),
            "volume": int(row["Volume"]),
        })

    return sorted(rows, key=lambda r: r["date"])