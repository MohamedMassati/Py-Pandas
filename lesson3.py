import pandas as pd

df = pd.read_csv("data/orders.csv")

df["revenue"] = df["quantity"] * df["unit_price"]

print(df, "\n\n")

# total revenue for each product
print(df.groupby("product")["revenue"].sum())

# total revenue for each region
print(df.groupby("region")["revenue"].sum())

# total quantity sold for each product
print(df.groupby("product")["quantity"].sum())

# sorted products by revenue from highest to lowest
print(df.groupby("product")["revenue"].sum().sort_values(ascending=False))

#aggregate multiple statistics for each product
product_analysis = df.groupby("product").agg(
    total_quantity=("quantity", "sum"),
    total_revenue=("revenue", "sum"),
    average_revenue=("revenue", "mean"),
    number_of_orders=("order_id", "count")
)

print(product_analysis)