import pandas as pd
import os

RAW_DIR = "data/raw"
CLEANED_DIR = "data/cleaned"

os.makedirs(CLEANED_DIR, exist_ok=True)

# 1. olist_orders_dataset.csv
orders = pd.read_csv(os.path.join(RAW_DIR, "olist_orders_dataset.csv"))
orders["order_purchase_timestamp"] = pd.to_datetime(orders["order_purchase_timestamp"])
orders["order_approved_at"] = pd.to_datetime(orders["order_appreoved_at"])
orders["order_delivered_carrier_date"] = pd.to_datetime(orders["order_delivered_carrier_date"])
orders["order_delivered_customer_date"] = pd.to_datetime(orders["order_delivered_customer_date"])
orders["order_estimated_delivery_date"] = pd.to_datetime(orders["order_estimated_delivery_date"])
orders.to_csv(os.path.join(CLEANED_DIR, "orders_cleaned.csv"), index=False)

# 2. olist_customers_dataset.csv
customers = pd.read_csv(os.path.join(RAW_DIR, "olist_customers_dataset.csv"))
customers.dropna(inplace=True)
customers.to_csv(os.path.join(CLEANED_DIR, "customers_cleaned.csv"), index=False)

# 3. olist_order_items_dataset.csv
order_items = pd.read_csv(os.path.join(RAW_DIR, "olist_order_items_dataset.csv"))
order_items.dropna(inplace=True)
order_items.to_csv(os.path.join(CLEANED_DIR, "order_items_cleaned.csv"), index=False)

# 4. olist_order_payments_dataset.csv
payments = pd.read_csv(os.path.join(RAW_DIR, "olist_order_payments_dataset.csv"))
payments.dropna(inplace=True)
payments.to_csv(os.path.join(CLEANED_DIR, "order_payments_cleaned.csv"), index=False)

# 5. olist_order_reviews_dataset.csv
reviews = pd.read_csv(os.path.join(RAW_DIR, "olist_order_reviews_dataset.csv"))
reviews["review_creation_date"] = pd.to_datetime(reviews["review_creation_date"])
reviews["review_answer_timestamp"] = pd.to_datetime(reviews["review_answer_timestamp"])
reviews.dropna(inplace=True)
reviews.to_csv(os.path.join(CLEANED_DIR, "order_reviews_cleaned.csv"), index=False)

# 6. olist_products_dataset.csv
products = pd.read_csv(os.path.join(RAW_DIR, "olist_products_dataset.csv"))
products.fillna("unknown", inplace=True)
products.to_csv(os.path.join(CLEANED_DIR, "products_cleaned.csv"), index=False)

# 7. olist_sellers_dataset.csv
sellers = pd.read_csv(os.path.join(RAW_DIR, "olist_sellers_dataset.csv"))
sellers.dropna(inplace=True)
sellers.to_csv(os.path.join(CLEANED_DIR, "sellers_cleaned.csv"), index=False)

# 8. olist_geolocation_dataset.csv
geo = pd.read_csv(os.path.join(RAW_DIR, "olist_geolocation_dataset.csv"))
geo.dropna(inplace=True)
geo.to_csv(os.path.join(CLEANED_DIR, "geolocation_cleaned.csv"), index=False)

# 9. product_category_name_translation.csv
category_translation = pd.read_csv(os.path.join(RAW_DIR, "product_category_name_translation.csv"))
category_translation.dropna(inplace=True)
category_translation.to_csv(os.path.join(CLEANED_DIR, "category_translation_cleaned.csv"), index=False)

print("✅ All files cleaned and saved to:", CLEANED_DIR)
