import pandas as pd

# Load the dataset
df = pd.read_csv("sales_data.csv")

# Show first 5 rows
print("First 5 rows:")
print(df.head())

# Dataset information
print("\nDataset Info:")
print(df.info())

# Shape of dataset
print("\nRows and Columns:")
print(df.shape)

# Column names
print("\nColumn Names:")
print(df.columns)
# Check missing values
print("\nMissing values:")
print(df.isnull().sum())
# Fill missing values with 0
df.fillna(0, inplace=True)

# Remove duplicate rows
df.drop_duplicates(inplace=True)
# Total sales
total_sales = df["Total_Sales"].sum()

# Average sales
average_sales = df["Total_Sales"].mean()

# Highest and lowest sales
highest_sale = df["Total_Sales"].max()
lowest_sale = df["Total_Sales"].min()

# Best-selling product
best_product = df.groupby("Product")["Total_Sales"].sum().idxmax()

print("\n--- Sales Analysis ---")
print(f"Total Sales: ₹{total_sales:.2f}")
print(f"Average Sales: ₹{average_sales:.2f}")
print(f"Highest Sale: ₹{highest_sale:.2f}")
print(f"Lowest Sale: ₹{lowest_sale:.2f}")
print(f"Best-Selling Product: {best_product}")

