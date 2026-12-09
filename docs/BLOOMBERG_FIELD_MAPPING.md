# Bloomberg Field Mapping

## Access mode

APPROVED_SAMPLE

The source is `data/sample/bloomberg_reference_sample.json`. It is an approved teaching sample, not a live Bloomberg connection; `LIVE` mode is not used.

## Market instruments

| Role | Canonical ticker | Bloomberg identifier |
|---|---|---|
| instrument | AAPL | AAPL US Equity |
| benchmark | SP500 | SPX Index |

## Field mapping

| MarketPulse field | Source field | Type |
|---|---|---|
| date | observation_date | string (YYYY-MM-DD) |
| ticker | canonical_ticker (series metadata) | string |
| open | open_value | float |
| high | high_value | float |
| low | low_value | float |
| close | close_value | float |
| volume | volume_value | integer |

## Example

Example taken from the approved sample (first AAPL observation):

```json
{
  "observation_date": "2026-09-01",
  "open_value": 249.2,
  "high_value": 251.5,
  "low_value": 248,
  "close_value": 250,
  "volume_value": 38000000
}
```

The corresponding canonical row is:

```json
{
  "date": "2026-09-01",
  "ticker": "AAPL",
  "open": 249.2,
  "high": 251.5,
  "low": 248,
  "close": 250,
  "volume": 38000000
}
```

## Limits and TD10 handoff

This sample does not use a real Bloomberg connection. The field names used in LIVE mode have not been verified, so none are assumed here. TD10 can implement the conversion using this mapping as its reference.