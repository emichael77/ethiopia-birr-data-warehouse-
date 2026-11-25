import requests
from datetime import date
from pathlib import Path

# Project root = the folder above extract/, so the script works from any directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = PROJECT_ROOT / "data" / "raw"

# NBE official birr rates, as CSV, starting June 2024 (before the July 2024 float)
URL = "https://api.frankfurter.dev/v2/rates.csv?base=etb&providers=nbe&from=2024-06-01"

# 1. Ask for the data (give up after 30 seconds)
response = requests.get(URL, timeout=30)    # URL with no quotes = use the variable
response.raise_for_status()                  # stop here if the server sent back an error
print(response.status_code)

# 2. Build the file name with today's date, e.g. data/raw/nbe_rates_2026-11-23.csv
today = date.today().isoformat()
RAW_DIR.mkdir(parents=True, exist_ok=True)   # create data/raw if it's missing
out_path = RAW_DIR / f"nbe_rates_{today}.csv"

# 3. Save the raw CSV, untouched
out_path.write_text(response.text, encoding="utf-8")
print(f"Saved {len(response.text):,} characters to {out_path}")