"""LangChain tool for querying key China & global macroeconomic indicators via AKShare."""

from __future__ import annotations

import logging
from typing import Literal, Annotated, NamedTuple, Callable

import akshare as ak
import pandas as pd
from langchain.tools import tool

logger = logging.getLogger(__name__)

MAX_ROWS = 15

IndicatorKey = Literal[
    "leverage_ratio",
    "lpr_rates",
    "unemployment_rate",
    "social_financing",
    "gdp_yoy",
    "cpi_yoy",
    "ppi_yoy",
    "us_cpi_yoy",
    "trade_balance",
    "money_supply",
    "fx_gold_reserves",
    "epu_index",
]


class IndicatorMeta(NamedTuple):
    fetch: Callable[[], pd.DataFrame]
    description: str
    source: str


INDICATOR_MAP: dict[str, IndicatorMeta] = {
    "leverage_ratio": IndicatorMeta(
        ak.macro_cnbs,
        "Leverage Ratio (Household / Corporate / Government)",
        "National Institution for Finance & Development",
    ),
    "lpr_rates": IndicatorMeta(
        ak.macro_china_lpr,
        "LPR (Loan Prime Rate)",
        "East Money",
    ),
    "unemployment_rate": IndicatorMeta(
        ak.macro_china_urban_unemployment,
        "Urban Surveyed Unemployment Rate",
        "National Bureau of Statistics",
    ),
    "social_financing": IndicatorMeta(
        ak.macro_china_shrzgm,
        "Aggregate Social Financing Increment",
        "Ministry of Commerce",
    ),
    "gdp_yoy": IndicatorMeta(
        ak.macro_china_gdp_yearly,
        "China GDP Year-over-Year Growth",
        "Jin10 Data",
    ),
    "cpi_yoy": IndicatorMeta(
        ak.macro_china_cpi_yearly,
        "China CPI Year-over-Year",
        "Jin10 Data",
    ),
    "ppi_yoy": IndicatorMeta(
        ak.macro_china_ppi_yearly,
        "China PPI Year-over-Year",
        "Jin10 Data",
    ),
    "us_cpi_yoy": IndicatorMeta(
        ak.macro_usa_cpi_yoy,
        "US CPI Year-over-Year",
        "East Money",
    ),
    "trade_balance": IndicatorMeta(
        ak.macro_china_trade_balance,
        "China Trade Balance (USD)",
        "Jin10 Data",
    ),
    "money_supply": IndicatorMeta(
        ak.macro_china_supply_of_money,
        "Money Supply (M0 / M1 / M2)",
        "Sina Finance",
    ),
    "fx_gold_reserves": IndicatorMeta(
        ak.macro_china_fx_gold,
        "Foreign Exchange & Gold Reserves",
        "East Money",
    ),
    "epu_index": IndicatorMeta(
        lambda: ak.article_epu_index(symbol="China"),
        "Economic Policy Uncertainty Index",
        "EPU Official Website",
    ),
}


@tool
def get_china_macro_data(
    indicator: Annotated[
        IndicatorKey,
        "Name of the macroeconomic indicator to query",
    ],
) -> str:
    """Query key China & global macroeconomic indicators (GDP, CPI, leverage ratio, money supply, etc.).

    Returns the most recent historical data series for the chosen indicator
    formatted as a Markdown table.
    """
    meta = INDICATOR_MAP.get(indicator)
    if meta is None:
        available = ", ".join(INDICATOR_MAP)
        return f"Error: indicator '{indicator}' not found. Available indicators: {available}"

    try:
        df = meta.fetch()
    except Exception:
        logger.exception("Failed to fetch indicator '%s'", indicator)
        return f"Error: failed to fetch data for '{indicator}'. Please try again later."

    if df.empty:
        return f"No data returned for indicator '{indicator}'."

    truncated = len(df) > MAX_ROWS
    if truncated:
        df = df.tail(MAX_ROWS)

    lines = [
        f"### {meta.description}",
        f"**Source:** {meta.source}",
        "",
        df.to_markdown(index=False),
    ]
    if truncated:
        lines.append(f"\n*Note: only the most recent {MAX_ROWS} records are shown.*")

    return "\n".join(lines)
