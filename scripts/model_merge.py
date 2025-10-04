import pandas as pd
import os

CLEANED_DIR = "data/cleaned"
MERGED_DIR = "data/warehouse"

os.makedirs(MERGED_DIR, exist_ok=True)

# Load cleaned data
orders = pd.read_csv(os.path.join(CLEANED_DIR, "orders_cleaned.csv"), parse_dates=["order_purchase_timestamp"])
customers = pd.read_csv(os.path.join(CLEANED_DIR, "customers_cleaned.csv"))
order_items = pd.read_csv(os.path.join(CLEANED_DIR, "order_items_cleaned.csv"))
payments = pd.read_csv(os.path.join(CLEANED_DIR, "order_payments_cleaned.csv"))
reviews = pd.read_csv(os.path.join(CLEANED_DIR, "order_reviews_cleaned.csv"), parse_dates=["review_creation_date", "review_answer_timestamp"])
products = pd.read_csv(os.path.join(CLEANED_DIR, "products_cleaned.csv"))
sellers = pd.read_csv(os.path.join(CLEANED_DIR, "sellers_cleaned.csv"))
categories = pd.read_csv(os.path.join(CLEANED_DIR, "category_translation_cleaned.csv"))

# Merge product category translation
products = products.merge(categories, on='product_category_name', how='left')

# Merge order_items with products and sellers
order_items_merged = order_items.merge(products, on="product_id", how="left") \
                                .merge(sellers, on="seller_id", how="left")

# Merge order_items with payments and reviews
order_base = orders.merge(customers, on="customer_id", how="left") \
                   .merge(order_items_merged, on="order_id", how="left") \
                   .merge(payments, on="order_id", how="left") \
                   .merge(reviews, on="order_id", how="left")

# Save merged dataset
order_base.to_csv(os.path.join(MERGED_DIR, "orders_full_merged.csv"), index=False)

print("✅ Data modeling and merging complete. File saved at:", os.path.join(MERGED_DIR, "orders_full_merged.csv"))
