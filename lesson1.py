import pandas as pd

df = pd.read_csv("data/orders.csv")

print(df[["product", "unit_price"]],"\n\n")

print(df[df["region"] == "East"],"\n\n")

print(df[df["quantity"] >= 5], "\n\n")

print(df[(df["product"]=="Notebook") & (df["region"]=="West")])