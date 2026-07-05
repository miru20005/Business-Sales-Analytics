import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("data/sales_data.csv", encoding="latin1", engine="python")

# Show columns
print("Columns in dataset:")
print(df.columns)

# -------------------------
# CREATE SALES COLUMN
# -------------------------
df["Sales"] = df["Units Sold"] * df["Unit Price"]

# Show sample data
print("\nFirst 5 rows:")
print(df.head())

# -------------------------
# TOTAL SALES
# -------------------------
print("\nTotal Sales:", df["Sales"].sum())

# -------------------------
# TOP ITEM TYPES
# -------------------------
top_items = df.groupby("Item Type")["Sales"].sum().sort_values(ascending=False).head(10)

print("\nTop Item Types:")
print(top_items)

# Bar chart - Top Items
plt.figure(figsize=(10,5))
top_items.plot(kind="bar")
plt.title("Top Item Types by Sales")
plt.xlabel("Item Type")
plt.ylabel("Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# -------------------------
# REGION ANALYSIS
# -------------------------
region_sales = df.groupby("Region")["Sales"].sum()

print("\nRegion Sales:")
print(region_sales)

# Bar chart - Region
plt.figure(figsize=(8,5))
region_sales.plot(kind="bar", color="orange")
plt.title("Region-wise Sales")
plt.xlabel("Region")
plt.ylabel("Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# -------------------------
# COUNTRY ANALYSIS (optional)
# -------------------------
country_sales = df.groupby("Country")["Sales"].sum().sort_values(ascending=False).head(10)

print("\nTop Countries:")
print(country_sales)