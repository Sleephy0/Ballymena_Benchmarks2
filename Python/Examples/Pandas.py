import pandas as pd

#Creating Series and DataFrames
#Series: 1D labeled array
prices = pd.Series([19.99, 29.99, 4.99], name="price")

#DataFrame: 2D tabular data structure
data = {
    "name": ["Laptop", "Mouse", "Keyboard", "Monitor"],
    "category": ["Tech", "Tech", "Tech", "Tech"],
    "price": [999.99, 25.50, 49.99, 199.99],
    "stock": [5, 50, 0, 12]
}
df = pd.DataFrame(data)

#Inspecting Data
print(df.head(2))        #View first N rows
print(df.info())         #Data types and non-null counts
print(df.describe())     #Summary statistics for numerical columns

#Selecting & Filtering
#Selecting single column (Series) or multiple columns (DataFrame)
names = df["name"]
tech_spec = df[["name", "price"]]

#Filter rows (Boolean Indexing)
in_stock = df[df["stock"] > 0]
cheap_and_in_stock = df[(df["price"] < 100) & (df["stock"] > 0)]

#Selection using loc (label-based) and iloc (integer index-based)
first_row = df.iloc[0]                 #First row by position
laptop_price = df.loc[0, "price"]      #Row index 0, column 'price'

#Adding & Modifying Columns
df["total_value"] = df["price"] * df["stock"]
df["is_available"] = df["stock"] > 0

#GroupBy & Aggregation
sales_data = {
    "store": ["North", "North", "South", "South", "North"],
    "sales": [100, 150, 200, 50, 120]
}
sales_df = pd.DataFrame(sales_data)
store_totals = sales_df.groupby("store")["sales"].sum()
print(store_totals)