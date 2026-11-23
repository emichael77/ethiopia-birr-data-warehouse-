import requests
from datetime import date
from pathlib import Path

# Project root = the folder above extract/, so the script works from any directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = PROJECT_ROOT / "data" / "raw"

URL= "https://api.frankfurter.dev/v2/rates.csv?base=etb&providers=nbe&from=2024-06-01"

# Fetch NBE rates from the Frankfurter API and save to a CSV file
response = requests.get("URL", timeout=30)
response.raise_for_status()  # Raise an error for bad responses

print(response.status_code)

today = date.today() .isoformat()
RAW_DIR.mkdir(parents=True, exist_ok=True)  # create data/raw if it's missing
out_path= RAW_DIR / f"nbe_rates_{today}.csv"

out_path.write_text(response.text, encoding="utf-8")
print(f"Saved{len(response.text):,} characters to {out_path}")

