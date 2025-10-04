import pandas as pd
import mysql.connector
from dotenv import load_dotenv
import os

# Load .env for DB credentials
load_dotenv()
host = os.getenv("DB_HOST")
user = os.getenv("DB_USER")
password = os.getenv("DB_PASSWORD")
database = os.getenv("DB_NAME")

# Load the CSV
df = pd.read_csv("data/warehouse/orders_full_merged.csv")

# Replace NaN with None for MySQL compatibility
df = df.where(pd.notnull(df), None)

# Connect to MySQL
conn = mysql.connector.connect(
    host=host,
    user=user,
    password=password,
    database=database
)
cursor = conn.cursor()

# Create table query dynamically based on DataFrame columns
table_name = "orders_full_merged"

create_table_query = f"CREATE TABLE IF NOT EXISTS {table_name} ("
for col in df.columns:
    col_type = "VARCHAR(255)"
    if "date" in col or "timestamp" in col:
        col_type = "DATETIME"
    elif df[col].dtype in ['int64', 'float64']:
        col_type = "FLOAT"
    create_table_query += f"{col} {col_type}, "
create_table_query = create_table_query.rstrip(", ") + ");"

cursor.execute(create_table_query)

# Insert data
placeholders = ", ".join(["%s"] * len(df.columns))
insert_query = f"INSERT INTO {table_name} ({', '.join(df.columns)}) VALUES ({placeholders})"

for row in df.itertuples(index=False, name=None):
    cursor.execute(insert_query, row)

conn.commit()
cursor.close()
conn.close()

print("✅ Data inserted successfully.")
