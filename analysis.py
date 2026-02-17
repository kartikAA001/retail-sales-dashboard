import pandas as pd

df = pd.read_csv(r"D:\ecommerce analytics project\data\SampleSuperstore.csv")

# print("\ncolumns:\n",df.columns)
# print("\nFirst five rows:\n",df.head())
# print("\nShapes:\n",df.shape)
# print("\nDescribe:\n",df.describe())
# print("\nInfo:")
# print(df.info())

# print("\nNumber of duplicate rows:", df.duplicated().sum())
# df = df.drop_duplicates()
# print("\nShape after dropping duplicates:",df.shape)

# print("\nMissing value in each column:\n")
# print(df.isnull().sum())

# print(df.dtypes)

# total_sales = df["Sales"].sum()
# total_profit = df["Profit"].sum()
# print(f"Total sales: {total_sales}")
# print(f"Total profit: {total_profit}")

# sales_by_category = df.groupby("Category")["Sales"].sum()
# print("\nTotal sales by category:\n")
# print(sales_by_category)

# profit_by_category = df.groupby("Category")["Profit"].sum()
# print("\nTotal profit by category:")
# print(profit_by_category)

# total_quantity = df["Quantity"].sum()
# print(f"\nTotal quantity sold: {total_quantity}")

# total_quantity_by_category = df.groupby("Category")["Quantity"].sum()
# print("\nTotal quantity sold by category:\n")
# print(total_quantity_by_category)

# sales_by_sub_category = df.groupby("Sub-Category")["Sales"].sum()
# print("\nTotal sales by sub_category:\n")
# print(sales_by_sub_category)

# profit_by_sub_category = df.groupby("Sub-Category")["Profit"].sum()
# print("\nTotal profit by sub-category:\n")
# print(profit_by_sub_category)

# quantity_by_sub_category = df.groupby("Sub-Category")["Quantity"].sum()
# print("\nTotal quantity sold by sub-category\n")
# print(quantity_by_sub_category)

# sales_by_region = df.groupby("Region")["Sales"].sum()
# print("\nTotal sales by region\n")
# print(sales_by_region)

# profit_by_region = df.groupby("Region")["Profit"].sum()
# print("\nTotal profit by region\n")
# print(profit_by_region)

# quantity_by_region = df.groupby("Region")["Quantity"].sum()
# print("\nTotal quantitiy sold by region\n")
# print(quantity_by_region)

# pd.options.display.float_format = '{:,.2f}'.format

# segment_sales = df.groupby("Segment")["Sales"].sum()
# print("\nTotal sales by segment\n")
# print(segment_sales)

# segment_profit = df.groupby("Segment")["Profit"].sum()
# print("\nTotal profit by segment\n")
# print(segment_profit)

# print("\nTop 10 cities by sales:\n")
# print(
#     df.groupby("City")["Sales"].sum()
#     .sort_values(ascending=False)
#     .head(10)
# )

# print("\nTop 10 cities by profit:\n")
# print(
#     df.groupby("City")["Profit"].sum()
#     .sort_values(ascending=False)
#     .head(10)
# )


# ---- Dashboard Tables ----

kpi_table = pd.DataFrame({
    "Total Sales": [df["Sales"].sum()],
    "Total Profit": [df["Profit"].sum()],
    "Total Quantity": [df["Quantity"].sum()],
    "Average Discount": [df["Discount"].mean()]
})

category_table = df.groupby("Category")[["Sales", "Profit", "Quantity"]].sum().reset_index()

subcat_profit_table = df.groupby("Sub-Category")[["Profit"]].sum().reset_index()

region_table = df.groupby("Region")[["Sales", "Profit", "Quantity"]].sum().reset_index()

segment_table = df.groupby("Segment")[["Sales", "Profit", "Quantity"]].sum().reset_index()

top_cities_table = (
    df.groupby("City")[["Sales", "Profit"]].sum()
    .sort_values(by="Sales", ascending=False)
    .head(10)
    .reset_index()
)

kpi_table.to_csv("kpi_table.csv",index=False)
category_table.to_csv("category_table.csv",index=False)
subcat_profit_table.to_csv("subcat_profit_table.csv",index=False)
region_table.to_csv("region_table.csv",index=False)
segment_table.to_csv("segment_table.csv",index=False)
top_cities_table.to_csv("top_cities_table.csv",index=False)

print("\n✅ Dashboard CSV files created successfully.")