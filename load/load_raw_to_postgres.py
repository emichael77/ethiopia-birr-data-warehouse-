import os
from pathlib import Path
from urllib.parse import quote_plus

from dotenv import load_dotenv
from sqlalchemy import create_engine, text

import pandas as pd 
import json


# Project root = the folder above load/
PROJECT_ROOT = Path(__file__).resolve().parent.parent

RAW_DIR= PROJECT_ROOT / "data" / "raw" # where the raw data files are stored
# Read the .env file so os.getenv() can see PG_PASSWORD etc.
load_dotenv(PROJECT_ROOT / ".env")

# Build the connection address from the .env values
# format: postgresql://user:password@host:port/database
db_url = (
    f"postgresql+psycopg2://{os.getenv('PG_USER')}:{quote_plus(os.getenv('PG_PASSWORD'))}"
    f"@{os.getenv('PG_HOST')}:{os.getenv('PG_PORT')}/{os.getenv('PG_DB')}"
)
engine = create_engine(db_url)   # the "engine" = Python's connection to your database

# Create the raw schema (only if it doesn't exist yet)
with engine.begin() as conn:
    conn.execute(text("CREATE SCHEMA IF NOT EXISTS raw"))

print("Connected and raw schema is ready")

# Load NBE data

files=sorted(RAW_DIR.glob("nbe_rates_*.csv"))
if not files:
    raise FileNotFoundError("No nbe_rates_*.csv in data/raw. Run extract_nbe_rates.py first")
newest = files[-1]  # the last file in the sorted list is the newest

df = pd.read_csv(newest)
df.to_sql("nbe_rates", engine, schema="raw", if_exists="replace", index=False)
print(f"Loaded {len(df):,} rows from {newest.name} into raw.nbe_rates")

#Load World Bank data

INDICATORS=["FP.CPI.TOTL.ZG", "PA.NUS.FCRF", "BX.TRF.PWKR.CD.DT"]
frames=[]

for indicator in INDICATORS:
    files= sorted(RAW_DIR.glob(f"world_bank_{indicator}_*.json"))
    if not files:
        raise FileNotFoundError(f"No file for {indicator}. Run extract_world_bank.py first")
    newest = files[-1]
    
    data= json.loads(newest.read_text(encoding="utf-8"))
    records = data[1]
    frames.append(pd.json_normalize(records))
    
wb = pd.concat(frames, ignore_index=True)
wb.columns=[c.replace(".", "_") for c in wb.columns]  # replace dots with underscores in column names

wb.to_sql("world_bank_indicators", engine, schema="raw", if_exists="replace", index=False)
print(f"Loaded {len(wb):,} rows into raw.world_bank_indicators")

# Load food prices data

files=sorted(RAW_DIR.glob("food_prices_*.json"))
if not files:
    raise FileNotFoundError("No food_prices_*.json in data/raw. Run extract_food_prices.py first")
newest = files[-1]

data = json.loads(newest.read_text(encoding="utf-8"))
food= pd.DataFrame(data["data"])

food.to_sql("food_prices", engine, schema="raw", if_exists="replace", index=False)
print(f"Loaded {len(food):,} rows from {newest.name} into raw.food_prices")
