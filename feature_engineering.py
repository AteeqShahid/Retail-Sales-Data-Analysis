
import pandas as pd

# Load cleaned dataset
df = pd.read_csv("dataset/sales_data_cleaned.csv")

print("Original Cleaned Dataset:")
print(df)

# Feature 1: Sales Category
def sales_category(sales):
    if sales >= 50000:
        return "High Sales"
    elif sales >= 7000:
        return "Medium Sales"
    else:
        return "Low Sales"

df["Sales_Category"] = df["Total_Sales"].apply(sales_category)

# Feature 2: Quantity Category
def quantity_category(quantity):
    if quantity >= 4:
        return "Large Order"
    elif quantity >= 2:
        return "Medium Order"
    else:
        return "Small Order"

df["Quantity_Category"] = df["Quantity"].apply(quantity_category)

# Feature 3: High Value Order
df["High_Value_Order"] = df["Total_Sales"] >= 50000

# Display transformed dataset
print("\nFeature Engineered Dataset:")
print(df)

# Save transformed dataset
df.to_csv(
    "dataset/sales_data_featured.csv",
    index=False
)

print("\nFeature Engineered CSV Saved Successfully!")
