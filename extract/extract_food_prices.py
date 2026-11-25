import requests
from datetime import date
from pathlib import Path

# Project root = the folder above extract/, so the script works from any directory

PROJECT_ROOT = Path(__file__).parent.parent
RAW_DIR = PROJECT_ROOT / "data" / "raw"

URL= ("https://microdata.worldbank.org/api/tables/data/FCV/WLD_2021_RTFP-CTRY_v02_M"
    "?ISO3=ETH&limit=1000")

response = requests.get(URL, timeout=30)    # URL with no quotes = use the variable
response.raise_for_status()                  # stop here if the server sent back an error

data = response.json()
found = data["found"]
got = data["rows_count"]
if got <found:
    raise ValueError(f"Only got {got} of {found} rows; increase limit or add paging")
print(f"Got all {got} rows")

today = date.today().isoformat()
RAW_DIR.mkdir(parents=True, exist_ok=True)   # create data/raw if it's missing
out_path = RAW_DIR / f"food_prices_{today}.json"
out_path.write_text(response.text, encoding="utf-8")
print(f"Saved to {out_path.name}")
