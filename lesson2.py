import pandas as pd

df=pd.read_csv("data/orders.csv")

#add revenue column
df["revenue"] = df["quantity"] * df["unit_price"]

#calculate the total revenue
total_revenue=df["revenue"].sum()

print(df ,"\n")

print(total_revenue ,"\n")

#the max revenue
print(df["revenue"].max() ,"\n")

#the average revenue
print(f"{df['revenue'].mean():.2f} \n")

print(df["revenue"].agg([
    "sum",
    "mean",
    "max",
    "min"
]))