import pandas as pd
import sqlite3
import os

DB_PATH = 'db/ecommerce.db'
DATA_PATH = 'data/'

#connect(creates DB if it doesn't exist)
conn = sqlite3.connect(DB_PATH)
#load each csv into a table
files={
    "orders":"olist_orders_dataset.csv",
    "items":"olist_order_items_dataset.csv",
    "products":"olist_products_dataset.csv",
    "customers":"olist_customers_dataset.csv",
    "payments":"olist_order_payments_dataset.csv",
}

for table, filename in files.items():
    path = os.path.join(DATA_PATH, filename)
    df = pd.read_csv(path)
    df.to_sql(table, conn, if_exists='replace', index=False)
    print(f"Loaded {table} : {len(df)} rows")

conn.close()
print("Database created at", DB_PATH)