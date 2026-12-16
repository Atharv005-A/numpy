import pandas as pd
import matplotlib.pyplot as plt

# 1. Reading and Inspecting Data
df = pd.read_csv("sales.csv")

# print(df)
# print(df.head())       # First five records
# print(df.tail())       # Last five records
# print(df.shape)        # Number of rows and columns
# print(df.info())       # Column datatypes and non-null counts
# print(df.describe())   # Statistical summary (count, mean, min, max, std)
# print(df["Category"].unique())         # Unique category names
# print(df["Category"].value_counts())   # Count of each unique category

# 2. Sorting and Filtering
# exp = df[df["Price"] > 100]
# print(exp)

# Filtering by multiple conditions
# result = df[(df["Category"] == "Electronics") & (df["Price"] > 50)]
# print(result)

# Sorting by single column
# sorted_price = df.sort_values(by="Price", ascending=False)
# print(sorted_price)

# Sorting by multiple columns
# sorted_col = df.sort_values(by=["Category", "Price"], ascending=[True, False])
# print(sorted_col)

# 3. Handling Missing Values & Duplicates (Example Sandbox)
# data = {
#     "Name": ["Rohan", "Harshita", "Chitra", "Rohan", "Ameya", "Chitra"],
#     "marks": [85, None, 74, None, 91, 74],
#     "Attendance": [72, 56, None, 85, 72, None]
# }
# sample_df = pd.DataFrame(data)
# print(sample_df.isnull().sum())
# clean_df = sample_df.dropna()
# sample_df["marks"] = sample_df["marks"].fillna(sample_df["marks"].mean())
# sample_df["Attendance"] = sample_df["Attendance"].fillna(sample_df["Attendance"].mean())
# sample_df = sample_df.drop_duplicates() # Added missing ()

# 4. Feature Engineering & Calculations
df["revenue"] = df["Quantity"] * df["Price"]

# Create category based on price
# df["Price_Category"] = df["Price"].apply(
#     lambda x: "Premium" if x >= 100 else ("Medium" if x >= 30 else "Budget")
# )
# print(df[["Product", "Price", "Price_Category"]])

# Flat 10% discount
# df["Discount"] = df["Price"] * 0.10
# df["Disc_Price"] = df["Price"] - df["Discount"]
# print(df[["Product", "Price", "Discount", "Disc_Price"]])

# Category-specific discount
disc_rates = {
    "Electronics": 0.10,
    "Furniture": 0.15,
    "Office Supplies": 0.15,
    "Stationery": 0.08
}
# df["Discount_Rate"] = df["Category"].map(disc_rates)
# df["Final_Price"] = df["Price"] * (1 - df["Discount_Rate"])
# print(df[["Product", "Category", "Price", "Discount_Rate", "Final_Price"]])

# 5. Grouping and Aggregation
category_sales = df.groupby("Category")["revenue"].sum()
category_qty = df.groupby("Category")["Quantity"].sum()

category_report = df.groupby("Category").agg(
    Total_ord=("OrderID", "count"),
    Total_qty=("Quantity", "sum"),
    Total_rev=("revenue", "sum"),
    Avg_Unit_price=("Price", "mean")
)
# print(category_report.round(2))

# Overall summary
# print("Total Revenue:", df["revenue"].sum())
# print("Total quantity sold:", df["Quantity"].sum())
# print("Average revenue per order:", df["revenue"].mean())
# print("Highest order revenue:", df["revenue"].max())
# print("Lowest order revenue:", df["revenue"].min())
# print("Total orders:", df["OrderID"].count())

# 6. Visualization
df.groupby("Product")["revenue"].sum().plot(
    kind="bar",
    title="Product-Wise Revenue"
)

plt.show()
