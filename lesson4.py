import pandas as pd

df = pd.read_csv("data/orders.csv")

print(df.isnull().sum(), "\n\n")

print(df.duplicated().sum(), "\n\n")

print(df.describe(), "\n\n")

print(df.info(), "\n\n")

print(df.dtypes, "\n\n")