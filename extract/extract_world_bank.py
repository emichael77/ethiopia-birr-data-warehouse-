import requests
from datetime import date
from pathlib import Path

# Project root = the folder above extract/, so the script works from any directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = PROJECT_ROOT / "data" / "raw"

# Which World Bank indicator to fetch
INDICATOR = "FP.CPI.TOTL.ZG"  # Inflation, consumer prices (annual %)
URL = f"https://api.worldbank.org/v2/country/ETH/indicator/{INDICATOR}?format=json&per_page=100"

response = requests.get(URL, timeout=30)
response.raise_for_status()  # Raise an error for bad responses
print(response.status_code)

data = response.json()
records = data[1]  # The second element contains the actual records
print(f"Fetched {len(records)} records for {INDICATOR}")

today = date.today().isoformat()
RAW_DIR.mkdir(parents=True, exist_ok=True)  # create data/raw if it's missing
out_path = RAW_DIR / f"world_bank_{INDICATOR}_{today}.json"
out_path.write_text(response.text, encoding="utf-8")
print(f"Saved to {out_path}")

