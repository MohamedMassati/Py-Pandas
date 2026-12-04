CREATE TABLE orders (
    order_id INTEGER PRIMARY KEY,
    date TEXT NOT NULL,
    product TEXT NOT NULL,
    category TEXT NOT NULL,
    region TEXT NOT NULL,
    quantity INTEGER NOT NULL,
    unit_price REAL NOT NULL,
    customer TEXT NOT NULL
);

INSERT INTO orders (order_id, date, product, category, region, quantity, unit_price, customer) VALUES
    (1001, '2025-01-03', 'Notebook', 'Stationery', 'North', 3, 4.50, 'Amina'),
    (1002, '2025-01-05', 'Pen', 'Stationery', 'South', 10, 1.25, 'Leo'),
    (1003, '2025-01-08', 'Desk', 'Furniture', 'West', 1, 125.00, 'Noah'),
    (1004, '2025-01-10', 'Chair', 'Furniture', 'North', 2, 48.00, 'Mia'),
    (1005, '2025-01-12', 'Notebook', 'Stationery', 'East', 5, 4.50, 'Leo'),
    (1006, '2025-01-15', 'Lamp', 'Home', 'West', 2, 22.00, 'Amina'),
    (1007, '2025-01-18', 'Desk', 'Furniture', 'South', 1, 125.00, 'Emma'),
    (1008, '2025-01-20', 'Pen', 'Stationery', 'East', 12, 1.25, 'Noah'),
    (1009, '2025-01-23', 'Chair', 'Furniture', 'North', 1, 48.00, 'Leo'),
    (1010, '2025-01-26', 'Lamp', 'Home', 'South', 3, 22.00, 'Mia'),
    (1011, '2025-01-28', 'Notebook', 'Stationery', 'West', 2, 4.50, 'Emma'),
    (1012, '2025-01-30', 'Desk', 'Furniture', 'East', 1, 125.00, 'Amina');
