# Utilized AI to troubleshoot problem 4
#1.
#2.
#3.

# --- Exercise 1 ---
import pandas as pd
df = pd.read_csv("data/messy_sales.csv")
df.info()
print(df.isnull().sum())

# --- Exercise 2 ---
df.columns = df.columns.str.lower().str.replace(" ", "_")
print(df.columns.tolist())

# --- Exercise 3 ---
print("Shape before:", df.shape)
df = df.dropna(subset=["order_id", "order_date"])
df["quantity_sold"] = df["quantity_sold"].fillna(
    df["quantity_sold"].mean()
)
print("Shape after:", df.shape)
print(df.isnull().sum())

# --- Exercise 4 ---
df["order_date"] = pd.to_datetime(
    df["order_date"],
    errors="coerce"
)
print("Dates converted to NaT:")
print(df["order_date"].isnull().sum())
df["unit_price"] = df["unit_price"].str.replace(
    "$",
    "",
    regex=False
)
df["unit_price"] = df["unit_price"].str.replace(
    ",",
    "",
    regex=False #regex=False is used to treat the string as a literal string rather than a regex pattern
)
df["unit_price"] = df["unit_price"].astype(float)
df["quantity_sold"] = df["quantity_sold"].astype(int)
df["revenue"] = (
    df["unit_price"] * df["quantity_sold"]
).round(2)
print(df.dtypes)

# --- Exercise 5 ---
print("Duplicate rows:")
print(df.duplicated().sum()) #print the number of duplicate rows
df = df.drop_duplicates()
print("Shape after removing duplicates:")
print(df.shape)
