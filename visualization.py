
import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("dataset/sales_data_featured.csv")

# Chart 1: Product-wise Revenue
product_sales = df.groupby("Product")["Total_Sales"].sum()

plt.figure(figsize=(9, 5))
product_sales.plot(kind="bar", color="royalblue")

plt.title("Product-wise Revenue")
plt.xlabel("Products")
plt.ylabel("Revenue (PKR)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()


# Chart 2: Region-wise Revenue
region_sales = df.groupby("Region")["Total_Sales"].sum()

plt.figure(figsize=(9, 5))
region_sales.plot(kind="bar", color="orange")

plt.title("Region-wise Revenue")
plt.xlabel("Regions")
plt.ylabel("Revenue (PKR)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()


# Chart 3: Sales Category Distribution
category_count = df["Sales_Category"].value_counts()

plt.figure(figsize=(7, 7))
category_count.plot(
    kind="pie",
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Sales Category Distribution")
plt.ylabel("")
plt.tight_layout()
plt.show()


# Chart 4: Quantity vs Revenue
plt.figure(figsize=(9, 5))

plt.scatter(
    df["Quantity"],
    df["Total_Sales"],
    color="green",
    s=100
)

plt.title("Quantity vs Revenue")
plt.xlabel("Quantity")
plt.ylabel("Revenue (PKR)")
plt.tight_layout()
plt.show()

print("All Charts Created Successfully!")
