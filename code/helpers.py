# Settings and functions shared by the notebooks

import numpy as np

# Folders, relative to code/
RAW = "../data/raw"
PROCESSED = "../data/processed"
FIGURES = "../figures"

# The 14 pairs
BUY_PAIRS = ["CADJPY", "AUDUSD", "USDJPY", "EURUSD", "EURCHF", "GBPJPY", "USDCAD"]
SELL_PAIRS = ["GBPUSD", "EURGBP", "GBPCHF", "CHFJPY", "AUDJPY", "EURJPY", "USDCHF"]
ALL_PAIRS = BUY_PAIRS + SELL_PAIRS

# FRED: 3M and 10Y rates per currency, and the VIX
FRED_SERIES = {
    "USD_3M": "IR3TIB01USM156N", "USD_10Y": "IRLTLT01USM156N",
    "EUR_3M": "IR3TIB01EZM156N", "EUR_10Y": "IRLTLT01EZM156N",
    "GBP_3M": "IR3TIB01GBM156N", "GBP_10Y": "IRLTLT01GBM156N",
    "JPY_3M": "IR3TIB01JPM156N", "JPY_10Y": "IRLTLT01JPM156N",
    "CHF_3M": "IR3TIB01CHM156N", "CHF_10Y": "IRLTLT01CHM156N",
    "AUD_3M": "IR3TIB01AUM156N", "AUD_10Y": "IRLTLT01AUM156N",
    "CAD_3M": "IR3TIB01CAM156N", "CAD_10Y": "IRLTLT01CAM156N",
    "VIX": "VIXCLS",
}

# Daily FRED USD rates (NY noon) for 1999-2004; the 14 pairs are built from them
FRED_FX = {
    "EURUSD": "DEXUSEU",   # USD per EUR
    "USDJPY": "DEXJPUS",   # JPY per USD
    "USDCHF": "DEXSZUS",   # CHF per USD
    "GBPUSD": "DEXUSUK",   # USD per GBP
    "AUDUSD": "DEXUSAL",   # USD per AUD
    "USDCAD": "DEXCAUS",   # CAD per USD
}

# Overnight rates: fill the start of the CHF and JPY 3M series
FRED_BACKFILL = {"CHF_CALL": "IRSTCI01CHM156N", "JPY_CALL": "IRSTCI01JPM156N"}

# Fixed choices, set before any result
HISTORY_START = "1999-01-01"   # FRED history and S&P 500
START = "2005-01-01"           # Yahoo currency pairs
HOLDOUT_START = "2024-01-01"
# Fixed end: the last week ends Friday 13 Nov 2026
END = "2026-11-14"
FIRST_TEST_YEAR = 2007
# Last test year. Holdout 2024-2026 opened once, on 2026-11-16
LAST_TEST_YEAR = 2026
COST_BP = 3          # bp per unit of position change
SEED = 42
WEEKS_PER_YEAR = 52


def sharpe_ratio(weekly_returns, risk_free=0.0):
    # Annualised Sharpe. Portfolios: pass the CHF rate. Overlays: zero
    excess = weekly_returns - risk_free
    return excess.mean() / excess.std() * np.sqrt(WEEKS_PER_YEAR)


def overlay_size(weekly_factor, risk_budget=0.02):
    # Fixed exposure for the target risk, using pre-test volatility only
    before = weekly_factor[weekly_factor.index.year < FIRST_TEST_YEAR]
    return risk_budget / (before.std() * np.sqrt(WEEKS_PER_YEAR))


def max_drawdown(weekly_returns):
    # Max drawdown
    wealth = (1 + weekly_returns).cumprod()
    peak = wealth.cummax()
    return (wealth / peak - 1).min()
