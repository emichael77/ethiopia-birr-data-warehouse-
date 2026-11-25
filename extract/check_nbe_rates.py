import pandas as pd
from pathlib import Path

# Project root = the folder above extract/, so the script works from any directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = PROJECT_ROOT / "data" / "raw"

# Load the most recent rates file (names end in YYYY-MM-DD, so sorting = date order)
files = sorted(RAW_DIR.glob("nbe_rates_*.csv"))
if not files:
    raise SystemExit(f"No nbe_rates_*.csv in {RAW_DIR} - run extract_nbe_rates.py first.")
latest = files[-1]
print(f"Using {latest.name}")
df = pd.read_csv(latest)

# Keep only the USD rows (.copy() = make it a separate table, avoids a warning)
usd = df[df["quote"] == "USD"].copy()
print(usd.shape)

# The API gives USD per 1 birr, so flip it to get birr per 1 USD
usd["birr_per_usd"] = 1 / usd["rate"]

# Compare the first (oldest) and last (newest) rate
first = usd["birr_per_usd"].iloc[0]
last = usd["birr_per_usd"].iloc[-1]
pct_change = (last - first) / first * 100

# Print the results, rounded to 2 decimal places
print(f"First ({usd['date'].iloc[0]}): {round(first, 2)} birr per USD")
print(f"Last ({usd['date'].iloc[-1]}): {round(last, 2)} birr per USD")
print(f"Percentage change: {round(pct_change, 2)}%")