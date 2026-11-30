#1.
#2.
#3.

# --- Exercise 1 ---
import pandas as pd
df = pd.read_csv("data/messy_sales.csv")
df.info()
print(df.isnull().sum())