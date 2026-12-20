
import pandas as pd
import os

# Step 1: Create sales dataset
data = {
    "Order_ID": [101, 102, 103, 104, 105, 106,
                 107, 108, 109, 110, 111, 112],

    "Date": [
        "2026-01-01", "2026-01-02", "2026-01-03",
        "2026-01-04", "2026-01-05", "2026-01-06",
        "2026-01-07", "2026-01-08", "2026-01-09",
        "2026-01-10", "2026-01-11", "2026-01-12"
    ],

    "Product": [
        "Laptop", "Mouse", "Keyboard", "Laptop",
        "Monitor", "Mouse", "Keyboard", "Laptop",
        "Monitor", "Mouse", "Laptop", "Keyboard"
    ],

    "Category": [
        "Electronics", "Accessories", "Accessories",
        "Electronics", "Electronics", "Accessories",
        "Accessories", "Electronics", "Electronics",
        "Accessories", "Electronics", "Accessories"
    ],

    "Quantity": [2, 5, 3, 1, 2, 4, 2, 1, 3, 6, 2, 4],

    "Unit_Price": [
        80000, 1500, 2500, 80000, 30000, 1500,
        2500, 80000, 30000, 1500, 80000, 2500
    ],

    "Region": [
        "Punjab", "Sindh", "Punjab", "KPK",
        "Sindh", "Punjab", "KPK", "Punjab",
        "Sindh", "KPK", "Punjab", "Sindh"
    ],

    "Payment_Method": [
        "Cash", "Card", "Cash", "Online",
        "Card", "Cash", "Online", "Card",
        "Cash", "Online", "Cash", "Card"
    ]
}

# Step 2: Convert dictionary into DataFrame
df = pd.DataFrame(data)

# Step 3: Calculate total sales
df["Total_Sales"] = df["Quantity"] * df["Unit_Price"]

# Step 4: Create dataset folder
os.makedirs("dataset", exist_ok=True)

# Step 5: Save DataFrame as CSV
df.to_csv("dataset/sales_data.csv", index=False)

print("CSV file created successfully!")

# Step 6: Load CSV file
sales_df = pd.read_csv("dataset/sales_data.csv")

print("\nComplete Dataset:")
print(sales_df)

# Step 7: Display first five rows
print("\nFirst Five Rows:")
print(sales_df.head())

# Step 8: Display last five rows
print("\nLast Five Rows:")
print(sales_df.tail())

# Step 9: Dataset dimensions
print("\nDataset Shape:")
print(sales_df.shape)

# Step 10: Dataset information
print("\nDataset Information:")
sales_df.info()

# Step 11: Statistical summary
print("\nStatistical Summary:")
print(sales_df.describe())


# STEP 3: DATA INSPECTION

# 1. First five rows
print("\n--- FIRST FIVE ROWS ---")
print(sales_df.head())

# 2. Last five rows
print("\n--- LAST FIVE ROWS ---")
print(sales_df.tail())

# 3. Dataset shape
print("\n--- DATASET SHAPE ---")
print(sales_df.shape)

# 4. Column names
print("\n--- COLUMN NAMES ---")
print(sales_df.columns)

# 5. Data types
print("\n--- DATA TYPES ---")
print(sales_df.dtypes)

# 6. Dataset information
print("\n--- DATASET INFO ---")
sales_df.info()

# 7. Statistical summary
print("\n--- STATISTICAL SUMMARY ---")
print(sales_df.describe())

# 8. Missing values
print("\n--- MISSING VALUES ---")
print(sales_df.isnull().sum())

# 9. Duplicate records
print("\n--- DUPLICATE RECORDS ---")
print(sales_df.duplicated().sum())

