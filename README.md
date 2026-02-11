# Retail Sales Analysis and Automation Project

This project demonstrates a realistic end-to-end workflow that leverages **Microsoft Excel**, **VBA automation**, **Python**, **SQL databases**, and **market research** for business intelligence. It is designed as a portfolio piece that can be published on GitHub to showcase technical and analytical skills.

## Scenario

You work for a small retail company that sells a few products online and in store.  Management wants an automated way to:

- Import and clean transactional data from Excel/CSV files.
- Load the cleaned data into a relational database for repeatable reporting.
- Analyze sales performance and profitability by product.
- Compare internal pricing with competitors and perform cost‑benefit analysis for new initiatives.
- Build pricing/quote models and market profiles to support planning.

## Repository Contents

```
retail_project/
│   README.md                # Overview and instructions
│   retail.db                # SQLite database populated with sample data
│   schema.sql               # SQL script to create database tables
│   load_data.sql            # Optional SQL script for loading data into the DB
│   macros.bas               # VBA macro code for Excel automation
│
├── data/
│   customers.csv            # Synthetic customer data with segmentation labels
│   products.csv             # Sample product catalog with cost/price
│   sales.csv                # Six months of synthetic sales transactions
│   market_research.csv      # Competitor pricing and trend data
│
├── output/
│   sales_summary.xlsx       # Pivot-style summary of sales by product
│   cost_benefit_model.xlsx  # Excel model comparing marketing scenarios
│   pricing_model.xlsx       # Simple pricing/quote sheet with markup formulas
│
└── scripts/
    etl_analysis.py          # Python script to perform ETL and analysis
```

## How It Works

1. **ETL and Data Cleaning** (`scripts/etl_analysis.py`)

   - Uses **pandas** to read `customers.csv`, `products.csv` and `sales.csv`.
   - Cleans and merges the data, calculates total revenue/cost per sale and writes everything into a **SQLite** database (`retail.db`).
   - Performs aggregated analysis (sales count, total quantity, revenue, cost, profit) by product and exports the results to `output/sales_summary.xlsx`.

2. **Excel Pivot Tables & VBA Automation**

   - The summary workbook (`output/sales_summary.xlsx`) can be used as the source for Excel pivot tables.  The accompanying macro (`macros.bas`) refreshes all pivot tables and sends a notification email using Outlook.  Import the module into your Excel file (`Developer > Visual Basic > Import File...`) and run `RefreshPivotAndSendEmail` to automate weekly updates.

3. **Cost‑Benefit & Pricing Models**

   - `output/cost_benefit_model.xlsx` compares two scenarios (do nothing vs. marketing campaign) with implementation cost, expected revenue increase, cost savings and net benefit.  You can extend this sheet with additional scenarios or sensitivity analysis.
   - `output/pricing_model.xlsx` lists each product with its cost and a recommended price (2× markup).  Adjust the markup factor or formulas to build quotes for clients.

4. **Market Research & Customer Segmentation**

   - `data/market_research.csv` contains competitor pricing and trend information by product.  You can load this into Excel or Python to build competitor dashboards and identify market trends.
   - The `customers.csv` file includes a `segment` column (high/medium/low value) illustrating how segmentation can drive targeted marketing strategies.

## SQL Schema

```sql
-- schema.sql
CREATE TABLE Customers (
    customer_id INTEGER PRIMARY KEY,
    name TEXT,
    email TEXT,
    city TEXT,
    segment TEXT
);

CREATE TABLE Products (
    product_id INTEGER PRIMARY KEY,
    name TEXT,
    category TEXT,
    cost REAL,
    price REAL
);

CREATE TABLE Sales (
    sale_id INTEGER PRIMARY KEY,
    date TEXT,
    customer_id INTEGER REFERENCES Customers(customer_id),
    product_id INTEGER REFERENCES Products(product_id),
    quantity INTEGER,
    unit_price REAL,
    unit_cost REAL
);
```

Run the following commands to create the schema and load data from the CSV files (optional if using the Python script):

```bash
sqlite3 retail.db < schema.sql
sqlite3 retail.db ".mode csv" ".import data/customers.csv Customers" ".import data/products.csv Products" ".import data/sales.csv Sales"
```

## Running the Python Script

Ensure that **Python** with `pandas` and `sqlite3` is installed.  From the `retail_project` folder run:

```bash
python scripts/etl_analysis.py
```

This will recreate the database, populate it from the CSV files, and generate the `output/sales_summary.xlsx` report.

## Extending the Project

- **VBA Automation:** Modify `macros.bas` to perform additional automation (e.g., sending attachments, refreshing connections, exporting PDFs).
- **Market Profiles:** Create dashboards in Excel or Power BI that combine sales data with `market_research.csv` to identify opportunities or trends.
- **Cost‑Benefit Scenarios:** Extend the cost‑benefit sheet with more scenarios, Monte‑Carlo simulations, or sensitivity analysis.
- **Database Management:** Replace SQLite with PostgreSQL or MS SQL Server by adjusting the connection string in the Python script.
- **Proposals & Quotes:** Build on the `pricing_model.xlsx` to incorporate tiered discounts, volume pricing, or proposals; integrate with Word or PDF generation via Python.

This project ties together Excel automation, Python scripting, SQL databases, market research, cost‑benefit analysis, and pricing models into a cohesive workflow showcasing both analytical and technical skills.
