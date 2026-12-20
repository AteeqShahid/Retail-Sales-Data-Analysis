
import pandas as pd

# Load cleaned dataset
df = pd.read_csv("dataset/sales_data_featured.csv")

# Basic calculations
total_revenue = df["Total_Sales"].sum()
total_orders = df["Order_ID"].nunique()
total_quantity = df["Quantity"].sum()
average_sales = df["Total_Sales"].mean()

# Product analysis
product_sales = df.groupby("Product")["Total_Sales"].sum()
best_product = product_sales.idxmax()
best_product_revenue = product_sales.max()

# Region analysis
region_sales = df.groupby("Region")["Total_Sales"].sum()
best_region = region_sales.idxmax()
best_region_revenue = region_sales.max()

# Sales category analysis
category_count = df["Sales_Category"].value_counts() if "Sales_Category" in df.columns else None

# Revenue contribution
best_product_percentage = (
    best_product_revenue / total_revenue
) * 100

# Generate report
report = f"""
========================================
       RETAIL SALES ANALYSIS REPORT
========================================

1. GENERAL BUSINESS OVERVIEW

Total Revenue: Rs. {total_revenue:,.2f}
Total Orders: {total_orders}
Total Quantity Sold: {total_quantity}
Average Order Revenue: Rs. {average_sales:,.2f}

2. PRODUCT PERFORMANCE

Best Performing Product: {best_product}
Product Revenue: Rs. {best_product_revenue:,.2f}
Revenue Contribution: {best_product_percentage:.2f}%

All Product Sales:
{product_sales.to_string()}

3. REGIONAL PERFORMANCE

Best Performing Region: {best_region}
Region Revenue: Rs. {best_region_revenue:,.2f}

All Region Sales:
{region_sales.to_string()}

4. SALES CATEGORY DISTRIBUTION

{category_count.to_string() if category_count is not None else "Sales category unavailable"}

5. BUSINESS RECOMMENDATIONS

- Focus on the best-performing product.
- Investigate opportunities in lower-performing regions.
- Monitor product demand and inventory.
- Improve sales strategies using customer and order data.

========================================
             END OF REPORT
========================================
"""

# Print report
print(report)

# Save report
with open("dataset/business_analysis_report.txt", "w") as file:
    file.write(report)

print("Business Report Saved Successfully!")
