import requests
from datetime import date
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = PROJECT_ROOT / "data" / "raw"

# The 3 indicators we want                                    ← CHANGED: a list instead of one code
INDICATORS = [
    "FP.CPI.TOTL.ZG",      # inflation, annual %
    "PA.NUS.FCRF",         # official exchange rate, birr per USD (yearly average)
    "BX.TRF.PWKR.CD.DT",   # remittances received, USD
]

# These only need to happen once, so they stay OUTSIDE the loop
today = date.today().isoformat()
RAW_DIR.mkdir(parents=True, exist_ok=True)

for indicator in INDICATORS:                                  # ← NEW: repeat for each code
    # everything indented below runs 3 times, once per indicator
    url = f"https://api.worldbank.org/v2/country/ETH/indicator/{indicator}?format=json&per_page=100"

    response = requests.get(url, timeout=30)
    response.raise_for_status()

    records = response.json()[1]
    out_path = RAW_DIR / f"world_bank_{indicator}_{today}.json"
    out_path.write_text(response.text, encoding="utf-8")

    print(f"{indicator}: {len(records)} records → {out_path.name}")