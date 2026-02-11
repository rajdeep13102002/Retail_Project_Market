import pandas as pd
import sqlite3
import os

# Paths
DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data')
OUTPUT_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'output')
DB_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'retail.db')

# Read CSV files
customers_df = pd.read_csv(os.path.join(DATA_DIR, 'customers.csv'))
products_df = pd.read_csv(os.path.join(DATA_DIR, 'products.csv'))
sales_df = pd.read_csv(os.path.join(DATA_DIR, 'sales.csv'))

# Create SQLite database
conn = sqlite3.connect(DB_PATH)
c = conn.cursor()

# Recreate tables
c.execute('DROP TABLE IF EXISTS Customers')
c.execute('DROP TABLE IF EXISTS Products')
c.execute('DROP TABLE IF EXISTS Sales')

c.execute('''CREATE TABLE Customers (
                customer_id INTEGER PRIMARY KEY,
                name TEXT,
                email TEXT,
                city TEXT,
                segment TEXT
            )''')
c.execute('''CREATE TABLE Products (
                product_id INTEGER PRIMARY KEY,
                name TEXT,
                category TEXT,
                cost REAL,
                price REAL
            )''')
c.execute('''CREATE TABLE Sales (
                sale_id INTEGER PRIMARY KEY,
                date TEXT,
                customer_id INTEGER,
                product_id INTEGER,
                quantity INTEGER,
                unit_price REAL,
                unit_cost REAL,
                FOREIGN KEY (customer_id) REFERENCES Customers(customer_id),
                FOREIGN KEY (product_id) REFERENCES Products(product_id)
            )''')

# Load data into database
customers_df.to_sql('Customers', conn, if_exists='append', index=False)
products_df.to_sql('Products', conn, if_exists='append', index=False)
sales_df.to_sql('Sales', conn, if_exists='append', index=False)
conn.commit()

# Aggregated sales summary
summary = pd.read_sql_query('''
    SELECT P.name AS Product,
           COUNT(S.sale_id) AS Number_of_Sales,
           SUM(S.quantity) AS Total_Quantity,
           SUM(S.quantity * S.unit_price) AS Total_Revenue,
           SUM(S.quantity * S.unit_cost) AS Total_Cost,
           (SUM(S.quantity * S.unit_price) - SUM(S.quantity * S.unit_cost)) AS Profit
    FROM Sales S
    JOIN Products P ON S.product_id = P.product_id
    GROUP BY P.name
''', conn)

# Ensure output directory exists
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Save summary to Excel
summary.to_excel(os.path.join(OUTPUT_DIR, 'sales_summary.xlsx'), index=False)

print('ETL and analysis completed successfully.')
