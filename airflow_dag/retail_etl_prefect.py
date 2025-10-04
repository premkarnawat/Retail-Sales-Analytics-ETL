from prefect import flow, task
import pandas as pd
from sqlalchemy import create_engine
import os
from dotenv import load_dotenv

# === Load environment variables ===
load_dotenv()

# === CONFIG ===
CSV_FILE = os.path.abspath(os.path.join("..", "data", "warehouse", "orders_full_merged.csv"))
DB_URI = os.getenv("MYSQL_DATABASE_URI")  # Example: mysql+pymysql://user:pass@localhost/olist_db
TABLE_NAME = "retail_orders"

@task
def extract_data(path: str) -> pd.DataFrame:
    print(f"📥 Extracting data from: {path}")
    if not os.path.exists(path):
        raise FileNotFoundError(f"❌ File not found: {path}")
    df = pd.read_csv(path)
    return df

@task
def transform_data(df: pd.DataFrame) -> pd.DataFrame:
    print("🔧 Cleaning data...")
    df.drop_duplicates(inplace=True)
    df.dropna(subset=["order_id", "product_id", "payment_value"], inplace=True)
    df["order_purchase_timestamp"] = pd.to_datetime(df["order_purchase_timestamp"], errors="coerce")
    return df

@task
def load_data(df: pd.DataFrame, db_uri: str, table_name: str):
    print(f"📦 Loading data to DB table: {table_name}")
    engine = create_engine(db_uri)
    df.to_sql(table_name, engine, if_exists="replace", index=False)

@flow(name="Retail Sales ETL Flow")
def etl_pipeline():
    df_raw = extract_data(CSV_FILE)
    df_clean = transform_data(df_raw)
    load_data(df_clean, DB_URI, TABLE_NAME)

if __name__ == "__main__":
    etl_pipeline()
