import os
from pathlib import Path
from urllib.parse import quote_plus

from dotenv import load_dotenv
from sqlalchemy import create_engine, text

# Project root = the folder above load/
PROJECT_ROOT = Path(__file__).resolve().parent.parent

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