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