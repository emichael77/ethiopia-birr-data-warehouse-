import requests
from datetime import date
from pathlib import Path

# Project root = the folder above extract/, so it works from any directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = PROJECT_ROOT / "data" / "raw"

# The 3 World Bank indicators for Ethiopia
INDICATORS = [
    "FP.CPI.TOTL.ZG",      # inflation, annual %
    "PA.NUS.FCRF",         # official exchange rate, birr per USD (yearly average)
    "BX.TRF.PWKR.CD.DT",   # money transfer received, USD
]

# Same for every indicator, so done once, outside the loop
today = date.today().isoformat()
RAW_DIR.mkdir(parents=True, exist_ok=True)

for indicator in INDICATORS:
    # everything indented below runs once per indicator
    url = f"https://api.worldbank.org/v2/country/ETH/indicator/{indicator}?format=json&per_page=100"

    # 1. Ask for the data
    response = requests.get(url, timeout=30)
    # Checking for any error response
    response.raise_for_status()

    # 2. Make sure real data came back (World Bank can send an error inside a 200)
    data = response.json()
    if len(data) < 2 or not data[1]:
        raise ValueError(f"No data returned for {indicator}: {data}")
    records = data[1]

    # 3. Save the raw JSON, untouched
    out_path = RAW_DIR / f"world_bank_{indicator}_{today}.json"
    out_path.write_text(response.text, encoding="utf-8")
    print(f"{indicator}: {len(records)} records → {out_path.name}")