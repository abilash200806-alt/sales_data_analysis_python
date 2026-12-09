
# ==========================================
# SALES DATA ANALYSIS PROJECT
# ==========================================

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Set visualization style
sns.set_style("whitegrid")

# ==========================================
# 1. LOAD DATASET
# ==========================================

script_dir = Path(__file__).resolve().parent
df = pd.read_csv(script_dir / "sales_data.csv")

df = df.rename(
    columns={
        "Sale_Date": "Date",
        "Quantity_Sold": "Quantity",
        "Product_Category": "Category",
        "Product_ID": "Product",
    }
)

print("\n========== SALES DATASET ==========")
print(df.head())

print("\nDataset Information:")
print(df.info())

print("\nDataset Shape:", df.shape)

# ==========================================
# 2. DATA CLEANING
# ==========================================

print("\n========== DATA CLEANING ==========")

print("Missing Values:")
print(df.isnull().sum())

print("Duplicate Rows:", df.duplicated().sum())

df.drop_duplicates(inplace=True)

# ==========================================
# 3. DATA ANALYSIS
# ==========================================

print("\n========== DESCRIPTIVE STATISTICS ==========")

print(df.describe(include="all"))

# ==========================================
# 4. SALES AND REVENUE ANALYSIS
# ==========================================

# Check that these column names exist in your CSV
# Change them if your dataset uses different names.

df["Revenue"] = df["Quantity"] * df["Unit_Price"]

total_revenue = df["Revenue"].sum()

total_orders = len(df)

total_quantity = df["Quantity"].sum()

average_revenue = df["Revenue"].mean()

print("\n========== SALES SUMMARY ==========")

print("Total Revenue:", total_revenue)
print("Total Orders:", total_orders)
print("Total Quantity Sold:", total_quantity)
print("Average Revenue:", round(average_revenue, 2))

# ==========================================
# 5. PRODUCT-WISE SALES ANALYSIS
# ==========================================

product_sales = df.groupby("Product")["Revenue"].sum()

print("\n========== PRODUCT-WISE SALES ==========")
print(product_sales.sort_values(ascending=False))

best_product = product_sales.idxmax()

print("\nBest Selling Product:", best_product)

# ==========================================
# 6. CATEGORY-WISE ANALYSIS
# ==========================================

category_sales = df.groupby("Category")["Revenue"].sum()

print("\n========== CATEGORY-WISE SALES ==========")
print(category_sales)

# ==========================================
# 7. REGION-WISE ANALYSIS
# ==========================================

region_sales = df.groupby("Region")["Revenue"].sum()

print("\n========== REGION-WISE SALES ==========")
print(region_sales)

# ==========================================
# 8. MONTHLY SALES ANALYSIS
# ==========================================

df["Date"] = pd.to_datetime(df["Date"])

df["Month"] = df["Date"].dt.month_name()

monthly_sales = df.groupby(
    df["Date"].dt.to_period("M")
)["Revenue"].sum()

print("\n========== MONTHLY SALES ==========")
print(monthly_sales)

# ==========================================
# 9. DATA VISUALIZATION
# ==========================================

# Graph 1: Product-wise Sales

plt.figure(figsize=(10, 5))

product_sales.sort_values().plot(
    kind="bar",
    color="skyblue"
)

plt.title("Product-wise Sales Analysis")
plt.xlabel("Product")
plt.ylabel("Revenue")

plt.tight_layout()
plt.savefig(script_dir / "product_sales.png")
plt.close()


# Graph 2: Category-wise Sales

plt.figure(figsize=(8, 6))

category_sales.plot(
    kind="pie",
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Category-wise Sales Distribution")
plt.ylabel("")

plt.tight_layout()
plt.savefig(script_dir / "category_sales.png")
plt.close()


# Graph 3: Region-wise Sales

plt.figure(figsize=(10, 5))

sns.barplot(
    x=region_sales.index,
    y=region_sales.values,
    hue=region_sales.index,
    palette="viridis",
    legend=False
)

plt.title("Region-wise Sales Analysis")
plt.xlabel("Region")
plt.ylabel("Revenue")

plt.tight_layout()
plt.savefig(script_dir / "region_sales.png")
plt.close()


# Graph 4: Monthly Sales Trend

plt.figure(figsize=(10, 5))

monthly_sales.plot(
    kind="line",
    marker="o",
    color="green"
)

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")

plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(script_dir / "monthly_sales.png")
plt.close()

# ==========================================
# 10. EXPORT RESULTS
# ==========================================

df.to_csv(script_dir / "sales_analysis_output.csv", index=False)

print("\n================================")
print("SALES ANALYSIS COMPLETED!")
print("================================")

print("Output file: sales_analysis_output.csv")
print("Charts generated successfully!")
