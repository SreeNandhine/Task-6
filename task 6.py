import sqlite3, csv

# Connect to database (creates if not exists)
con = sqlite3.connect('sales.db')
c = con.cursor()

# Create table
c.execute('CREATE TABLE IF NOT EXISTS online_sales(order_id TEXT, order_date TEXT, amount REAL, product_id TEXT);')

# Load CSV and insert data
with open('online_sales.csv', newline='') as f:
    dr = csv.DictReader(f)
    rows = [(r['order_id'], r['order_date'], float(r['amount']) if r['amount'] else 0, r['product_id']) for r in dr]
c.executemany('INSERT INTO online_sales(order_id,order_date,amount,product_id) VALUES(?,?,?,?);', rows)
con.commit()

# Verify and display results
print("✅ Loaded", c.execute("SELECT count(*) FROM online_sales").fetchone()[0], "rows")

print("\n📊 Monthly Revenue and Order Volume:")
query = """
SELECT
  strftime('%Y', order_date) AS year,
  strftime('%m', order_date) AS month,
  SUM(COALESCE(amount,0)) AS monthly_revenue,
  COUNT(DISTINCT order_id) AS order_volume
FROM online_sales
GROUP BY year, month
ORDER BY year, month;
"""
for row in c.execute(query):
    print(row)

con.close()
print("\n✅ Task Completed Successfully!")
