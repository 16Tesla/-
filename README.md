# China Macro Indicator Tool

A LangChain tool that queries key China & global macroeconomic indicators via [AKShare](https://github.com/akfamily/akshare).

## Supported Indicators

| Key | Description | Source |
|-----|-------------|--------|
| `leverage_ratio` | Leverage Ratio (Household / Corporate / Government) | National Institution for Finance & Development |
| `lpr_rates` | LPR (Loan Prime Rate) | East Money |
| `unemployment_rate` | Urban Surveyed Unemployment Rate | National Bureau of Statistics |
| `social_financing` | Aggregate Social Financing Increment | Ministry of Commerce |
| `gdp_yoy` | China GDP Year-over-Year Growth | Jin10 Data |
| `cpi_yoy` | China CPI Year-over-Year | Jin10 Data |
| `ppi_yoy` | China PPI Year-over-Year | Jin10 Data |
| `us_cpi_yoy` | US CPI Year-over-Year | East Money |
| `trade_balance` | China Trade Balance (USD) | Jin10 Data |
| `money_supply` | Money Supply (M0 / M1 / M2) | Sina Finance |
| `fx_gold_reserves` | Foreign Exchange & Gold Reserves | East Money |
| `epu_index` | Economic Policy Uncertainty Index | EPU Official Website |

## Quick Start

```bash
pip install -r requirements.txt
```

```python
from macro_tool import get_china_macro_data

result = get_china_macro_data.invoke({"indicator": "gdp_yoy"})
print(result)
```
