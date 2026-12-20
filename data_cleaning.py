
import pandas as pd

# Step 1: Create messy dataset

data = {
    "Order_ID": [101, 102, 103, 104, 105, 106, 106],
    "Product": [
        "Laptop", "Mouse", None, "Laptop",
        "Monitor", "Mouse", "Mouse"
    ],
    "Quantity": [2, 5, 3, None, 2, 4, 4],
    "Unit_Price": [80000, 1500, 2500, 80000, None, 1500, 1500],
    "Region": [
        "Punjab", "Sindh", "Punjab", "KPK",
        None, "Punjab", "Punjab"
    ]
}

df = pd.DataFrame(data)

print("Original Messy Dataset:")
print(df)

# Step 2: Check missing values

print("\nMissing Values:")
print(df.isnull().sum())

# Step 3: Check duplicate records

print("\nDuplicate Records:")
print(df.duplicated().sum())

# Step 4: Fill missing values

df["Product"] = df["Product"].fillna("Unknown")

df["Quantity"] = df["Quantity"].fillna(
    df["Quantity"].median()
)

df["Unit_Price"] = df["Unit_Price"].fillna(
    df["Unit_Price"].median()
)

df["Region"] = df["Region"].fillna("Unknown")

# Step 5: Remove duplicate records

df = df.drop_duplicates()

# Step 6: Convert data types

df["Quantity"] = df["Quantity"].astype(int)

df["Unit_Price"] = df["Unit_Price"].astype(int)

# Step 7: Calculate total sales

df["Total_Sales"] = df["Quantity"] * df["Unit_Price"]

# Step 8: Display cleaned dataset

print("\nCleaned Dataset:")
print(df)

# Step 9: Check missing values again

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

# Step 10: Check duplicates again

print("\nDuplicates After Cleaning:")
print(df.duplicated().sum())

# Step 11: Save cleaned dataset

df.to_csv("dataset/sales_data_cleaned.csv", index=False)

print("\nCleaned CSV Saved Successfully!")
