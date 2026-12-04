# Py-Pandas

Practice retrieving and analyzing the same sample sales data from CSV, Excel,
SQL, and an API-style JSON response with pandas. The files are in `data/`:

- `orders.csv` — comma-separated records
- `orders.xlsx` — an Excel workbook with an `Orders` sheet
- `orders.sql` — SQL to create and populate an `orders` table
- `orders_api.json` — a JSON response with the records in its `data` array

## Get started

Install pandas and the Excel reader, then run the examples from the repository
root:

```bash
python -m pip install pandas openpyxl
```

```python
import json
import sqlite3
from pathlib import Path

import pandas as pd

csv_orders = pd.read_csv("data/orders.csv", parse_dates=["date"])
excel_orders = pd.read_excel("data/orders.xlsx", parse_dates=["date"])

with sqlite3.connect(":memory:") as connection:
    connection.executescript(Path("data/orders.sql").read_text())
    sql_orders = pd.read_sql_query(
        "SELECT * FROM orders", connection, parse_dates=["date"]
    )

with open("data/orders_api.json", encoding="utf-8") as response_file:
    response = json.load(response_file)
api_orders = pd.json_normalize(response["data"])
api_orders["date"] = pd.to_datetime(api_orders["date"])
```

Each DataFrame contains the same 12 orders and these columns:
`order_id`, `date`, `product`, `category`, `region`, `quantity`, `unit_price`,
and `customer`. The JSON file represents a saved API response; it does not make
a network request.

## Exercises

Use the corresponding DataFrame from the examples above for each set.

### CSV

1. Load the CSV and inspect its shape, column types, and summary statistics.
2. Add a `revenue` column (`quantity * unit_price`) and find the three largest
   orders by revenue.
3. Group by `region` and calculate total quantity sold in each region.

### Excel

1. Load the `Orders` sheet and count orders by category.
2. Find the average unit price for each product.
3. Sort the orders by date and select those made after January 15, 2025.

### SQL

1. Load the SQL script into an in-memory SQLite database and read the table
   into pandas.
2. Use `pd.read_sql_query` to find total quantity sold by product.
3. Query the database for orders with a unit price greater than 20, then sort
   the results by price.

### API-style JSON

1. Read the response and compare its `count` value with the number of records
   in the normalized DataFrame.
2. Normalize the `data` array and find the number of unique customers.
3. Calculate total revenue by customer and sort from highest to lowest.

### Challenge

Calculate total revenue by category for all four sources. Check that the
results match.
