
import pandas as pd

# Load feature-engineered dataset
df = pd.read_csv("dataset/sales_data_featured.csv")

print("========== BASIC SALES ANALYSIS ==========")

# 1. Total Revenue
total_revenue = df["Total_Sales"].sum()
print("Total Revenue:", total_revenue)

# 2. Total Orders
total_orders = df["Order_ID"].nunique()
print("Total Orders:", total_orders)

# 3. Total Quantity Sold
total_quantity = df["Quantity"].sum()
print("Total Quantity Sold:", total_quantity)

# 4. Average Sales
average_sales = df["Total_Sales"].mean()
print("Average Sales:", average_sales)

print("\n========== PRODUCT ANALYSIS ==========")

# Revenue by Product
product_sales = df.groupby("Product")["Total_Sales"].sum()
print("\nRevenue by Product:")
print(product_sales)

# Best Selling Product by Revenue
best_product = product_sales.idxmax()
print("\nBest Product by Revenue:", best_product)

print("\n========== REGION ANALYSIS ==========")

# Revenue by Region
region_sales = df.groupby("Region")["Total_Sales"].sum()
print("\nRevenue by Region:")
print(region_sales)

# Best Region
best_region = region_sales.idxmax()
print("\nBest Region:", best_region)

print("\n========== CATEGORY ANALYSIS ==========")

# Sales Category Count
category_count = df["Sales_Category"].value_counts()
print("\nSales Category Count:")
print(category_count)

print("\n========== PAYMENT ANALYSIS ==========")

# Load original dataset for payment analysis
original_df = pd.read_csv("dataset/sales_data.csv")

payment_count = original_df["Payment_Method"].value_counts()
print("\nPayment Method Count:")
print(payment_count)

print("\n========== BUSINESS INSIGHTS ==========")

print("Highest Revenue Product:", best_product)
print("Highest Revenue Region:", best_region)
print("Total Revenue:", total_revenue)
print("Total Orders:", total_orders)

