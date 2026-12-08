import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import sqlite3

# Load cleaned dataset
df = pd.read_csv("data/cleaned_sales_data.csv")

# Create SQLite database
connection = sqlite3.connect("data/sales.db")

# Store cleaned data in SQL table
df.to_sql("sales", connection, if_exists="replace", index=False)

print("\nSales data successfully stored in SQLite database!")

# ==========================================
# SQL QUERIES
# ==========================================

# Execute first SQL query
query = "SELECT * FROM sales"

result = pd.read_sql_query(query, connection)

print("\n===== FIRST SQL QUERY RESULT =====")
print(result.head())

# Calculate total sales using SQL
query = "SELECT SUM(Sales) AS Total_Sales FROM sales"

result = pd.read_sql_query(query, connection)

print("\n===== TOTAL SALES USING SQL =====")
print(result)

# Calculate total profit using SQL
query = "SELECT SUM(Profit) AS Total_Profit FROM sales"

result = pd.read_sql_query(query, connection)

print("\n===== TOTAL PROFIT USING SQL =====")
print(result)
# Calculate sales by category using SQL
query = """
SELECT
    Category,
    SUM(Sales) AS Total_Sales
FROM sales
GROUP BY Category
"""

result = pd.read_sql_query(query, connection)

print("\n===== SALES BY CATEGORY USING SQL =====")
print(result)
# Display categories in descending order of sales
query = """
SELECT
    Category,
    SUM(Sales) AS Total_Sales
FROM sales
GROUP BY Category
ORDER BY Total_Sales DESC
"""

result = pd.read_sql_query(query, connection)

print("\n===== CATEGORY SALES RANKING =====")
print(result)
# Find categories with sales greater than $750,000
query = """
SELECT
    Category,
    SUM(Sales) AS Total_Sales
FROM sales
GROUP BY Category
HAVING SUM(Sales) > 750000
"""

result = pd.read_sql_query(query, connection)

print("\n===== CATEGORIES WITH SALES ABOVE $750,000 =====")
print(result)
# Find sales records with profit greater than $500
query = """
SELECT
    Category,
    Sales,
    Profit
FROM sales
WHERE Profit > 500
LIMIT 10
"""

result = pd.read_sql_query(query, connection)

print("\n===== SALES WITH PROFIT ABOVE $500 =====")
print(result)
# Count records in each product category
query = """
SELECT
    Category,
    COUNT(*) AS Total_Records
FROM sales
GROUP BY Category
"""

result = pd.read_sql_query(query, connection)

print("\n===== TOTAL RECORDS BY CATEGORY =====")
print(result)
# Calculate average sales by category
query = """
SELECT
    Category,
    AVG(Sales) AS Average_Sales
FROM sales
GROUP BY Category
"""

result = pd.read_sql_query(query, connection)

print("\n===== AVERAGE SALES BY CATEGORY =====")
print(result)
# Find minimum and maximum sales
query = """
SELECT
    MIN(Sales) AS Minimum_Sales,
    MAX(Sales) AS Maximum_Sales
FROM sales
"""

result = pd.read_sql_query(query, connection)

print("\n===== MINIMUM AND MAXIMUM SALES =====")
print(result)
# Filter records using AND condition
query = """
SELECT
    Category,
    Sales,
    Profit
FROM sales
WHERE Category = 'Technology'
AND Profit > 500
LIMIT 10
"""

result = pd.read_sql_query(query, connection)

print("\n===== TECHNOLOGY SALES WITH PROFIT ABOVE $500 =====")
print(result)
# Filter records using OR condition
query = """
SELECT
    Category,
    Sales,
    Profit
FROM sales
WHERE Category = 'Furniture'
OR Category = 'Technology'
LIMIT 10
"""

result = pd.read_sql_query(query, connection)

print("\n===== FURNITURE OR TECHNOLOGY SALES =====")
print(result)
# Find unique product categories
query = """
SELECT DISTINCT Category
FROM sales
"""

result = pd.read_sql_query(query, connection)

print("\n===== UNIQUE PRODUCT CATEGORIES =====")
print(result)
# Find sub-categories starting with C
query = """
SELECT DISTINCT
    "Sub-Category"
FROM sales
WHERE "Sub-Category" LIKE 'C%'
"""

result = pd.read_sql_query(query, connection)

print("\n===== SUB-CATEGORIES STARTING WITH C =====")
print(result)
# Filter categories using IN
query = """
SELECT
    Category,
    Sales,
    Profit
FROM sales
WHERE Category IN ('Furniture', 'Technology')
LIMIT 10
"""

result = pd.read_sql_query(query, connection)

print("\n===== SALES USING IN OPERATOR =====")
print(result)

# ==========================================
# BUSINESS METRICS USING PANDAS
# ==========================================

total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_quantity = df["Quantity"].sum()
average_sales = df["Sales"].mean()
average_discount = df["Discount"].mean()

# Display results
print("\n===== RETAIL SALES ANALYSIS =====")

print("Total Sales:", round(total_sales, 2))
print("Total Profit:", round(total_profit, 2))
print("Total Quantity Sold:", total_quantity)
print("Average Sales:", round(average_sales, 2))
print("Average Discount:", round(average_discount, 2))

# ==========================================
# SALES AND PROFIT BY CATEGORY
# ==========================================

# Sales by product category
category_sales = df.groupby("Category")["Sales"].sum()

print("\n===== SALES BY CATEGORY =====")
print(category_sales)

# Profit by product category
category_profit = df.groupby("Category")["Profit"].sum()

print("\n===== PROFIT BY CATEGORY =====")
print(category_profit)

# ==========================================
# SALES AND PROFIT BY REGION
# ==========================================

# Sales by region
region_sales = df.groupby("Region")["Sales"].sum()

print("\n===== SALES BY REGION =====")
print(region_sales)

# Profit by region
region_profit = df.groupby("Region")["Profit"].sum()

print("\n===== PROFIT BY REGION =====")
print(region_profit)

# ==========================================
# SALES AND PROFIT BY CUSTOMER SEGMENT
# ==========================================

# Sales by customer segment
segment_sales = df.groupby("Segment")["Sales"].sum()

print("\n===== SALES BY CUSTOMER SEGMENT =====")
print(segment_sales)

# Profit by customer segment
segment_profit = df.groupby("Segment")["Profit"].sum()

print("\n===== PROFIT BY CUSTOMER SEGMENT =====")
print(segment_profit)

# ==========================================
# SALES AND PROFIT BY SUB-CATEGORY
# ==========================================

# Sales by product sub-category
subcategory_sales = df.groupby("Sub-Category")["Sales"].sum()

print("\n===== SALES BY SUB-CATEGORY =====")
print(subcategory_sales.sort_values(ascending=False))

# Profit by product sub-category
subcategory_profit = df.groupby("Sub-Category")["Profit"].sum()

print("\n===== PROFIT BY SUB-CATEGORY =====")
print(subcategory_profit.sort_values(ascending=False))

# ==========================================
# DATA VISUALIZATION
# ==========================================

# Sales by Category Bar Chart
plt.figure(figsize=(8, 5))

sns.barplot(
    x=category_sales.index,
    y=category_sales.values
)

plt.title("Total Sales by Category")
plt.xlabel("Product Category")
plt.ylabel("Total Sales ($)")

plt.tight_layout()
plt.savefig("charts/sales_by_category.png")
plt.show()

# Profit by Category Bar Chart
plt.figure(figsize=(8, 5))

sns.barplot(
    x=category_profit.index,
    y=category_profit.values
)

plt.title("Total Profit by Category")
plt.xlabel("Product Category")
plt.ylabel("Total Profit ($)")

plt.tight_layout()
plt.savefig("charts/profit_by_category.png")
plt.show()

# Sales by Region Bar Chart
plt.figure(figsize=(8, 5))

sns.barplot(
    x=region_sales.index,
    y=region_sales.values
)

plt.title("Total Sales by Region")
plt.xlabel("Region")
plt.ylabel("Total Sales ($)")

plt.tight_layout()
plt.savefig("charts/sales_by_region.png")
plt.show()

# Profit by Region Bar Chart
plt.figure(figsize=(8, 5))

sns.barplot(
    x=region_profit.index,
    y=region_profit.values
)

plt.title("Total Profit by Region")
plt.xlabel("Region")
plt.ylabel("Total Profit ($)")

plt.tight_layout()
plt.savefig("charts/profit_by_region.png")
plt.show()

# Sales by Customer Segment Chart
plt.figure(figsize=(8, 5))

sns.barplot(
    x=segment_sales.index,
    y=segment_sales.values
)

plt.title("Total Sales by Customer Segment")
plt.xlabel("Customer Segment")
plt.ylabel("Total Sales ($)")

plt.tight_layout()
plt.savefig("charts/sales_by_segment.png")
plt.show()

# Profit by Customer Segment Chart
plt.figure(figsize=(8, 5))

sns.barplot(
    x=segment_profit.index,
    y=segment_profit.values
)

plt.title("Total Profit by Customer Segment")
plt.xlabel("Customer Segment")
plt.ylabel("Total Profit ($)")

plt.tight_layout()
plt.savefig("charts/profit_by_segment.png")
plt.show()

# Close database connection
connection.close()

print("\nAnalysis completed successfully!")
