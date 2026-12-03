# cmarketLab

Market analysis based on perpetual futures data (Binance USDT perps, hourly, 2021-09 → 2026-10).

```
cmarketlab/            reusable package
    data/              load, fetch, clean, transform data
    indicators/        market metrics and indicators
    models/            models of series (GARCH / EGARCH, regressions, regimes, ...)
    labels/            ex-post targets (swing pivots, forward outcomes), for evaluation only
    evaluation/        testing indicators against targets (AUC, shift tests, episodes)
    backtest/          positions, P&L, costs, performance metrics
    viz/               plotting helpers
research/              one folder per project: research/NN_project/[MM_part/] (index in research/README.md)
tests/                 tests of the package
cache/                 derived data (git-ignored)
```

## Setup

```
py -3.12 -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe -m pip install -e .
.venv\Scripts\python.exe -m pytest
```

## Example

```python
from cmarketlab.data import load_perps, panel, funding_per_hour
from cmarketlab import indicators as ind

df = load_perps(["BTC", "ETH", "XRP"], start="2024-01-01")
vol = ind.realised_vol(panel(df, "close"))                    # 30-day annualised, per symbol
carry = ind.annualised_funding(funding_per_hour(df), 24 * 7)  # trailing 7-day funding, per year
```

## Data

No data ships with the repository. The package reads one long Parquet table of Binance USD-M perpetuals, hourly,
from `$CMARKETLAB_SHARED_DATA/binance-perps-1h/binance_perps_1h.parquet` (see `cmarketlab/paths.py`). Provide your
own; Binance's public futures API and data.binance.vision cover prices, funding and open interest
(`cmarketlab/data/binance.py` fetches from the API).

- **Columns:** `symbol` (base asset, e.g. `BTC`), `date` (UTC), `open`, `high`, `low`, `close`, `volume`,
  `open_interest`, `funding_rate`, `est_funding_rate`, `long_liquidations`, `short_liquidations`, `marketcap`.
  Fields a symbol lacks are NaN.
- Derived data goes to `cache/` (git-ignored).
