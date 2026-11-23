import pandas as pd
from datetime import date
from pathlib import Path

# Project root = the folder above extract/, so the script works from any directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = PROJECT_ROOT / "data" / "raw"

# Load today's file (run extract_nbe_rates.py first so it exists)
today = date.today().isoformat()
df = pd.read_csv(RAW_DIR / f"nbe_rates_{today}.csv")

# Keep only the USD rows and show how many rows/columns there are
usd = df[df['quote'] == 'USD']
print(usd.shape)

# The API gives USD per 1 birr, so flip it to get birr per 1 USD
usd["birr_per_usd"] = 1 / usd["rate"]

# Compare the first (oldest) and last (newest) rate
first= usd["birr_per_usd"].iloc[0]
second = usd["birr_per_usd"].iloc[-1]
pct_change = (second - first) / first * 100

# Print the results, rounded to 2 decimal places
print(f"First ({usd['date'].iloc[0]}): {round(first,2)} birr per USD")
print(f"Last ({usd['date'].iloc[-1]}): {round(second,2)} birr per USD")
print(f"Percentage Change: {round(pct_change,2)}%")
