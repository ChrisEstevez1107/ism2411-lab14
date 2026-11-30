# Utilized AI to troubleshoot problem 4
#1. Fill seems the most ambiguous because seeing the values appear is more confusing and id rather now why they are missing.
#2. After revising my comments people whould know why i did what i did.
#3. I didnt expect there to be a max value of 9999 and it stood out because it was high than the other ones.

# --- Exercise 1 ---
import pandas as pd #import pandas because it is a powerful data manipulation library that allows for easy handling of structured data, such as CSV files. It provides data structures like DataFrames and Series, which are essential for data analysis tasks.
df = pd.read_csv("data/messy_sales.csv") #need to get the data file
df.info()
print(df.isnull().sum())

# --- Exercise 2 ---
df.columns = df.columns.str.lower().str.replace(" ", "_") # tell us what the columns are and how they are formatted because it is important to know what the data looks like before we start cleaning it. It also helps us identify any potential issues with the data, such as missing values or incorrect data types.
print(df.columns.tolist())

# --- Exercise 3 ---
print("Shape before:", df.shape)
df = df.dropna(subset=["order_id", "order_date"]) #shows that we are dropping rows with missing values in the "order_id" and "order_date" columns because these columns are essential for identifying and tracking orders. Missing values in these columns would make it difficult to analyze the data accurately, so we remove those rows to ensure the integrity of our dataset.
df["quantity_sold"] = df["quantity_sold"].fillna(
    df["quantity_sold"].mean()
)
print("Shape after:", df.shape) #print the shape of the DataFrame before and after dropping rows with missing values in the "order_id" and "order_date" columns. This helps us understand how many rows were removed and how it affects the overall dataset.
print(df.isnull().sum())

# --- Exercise 4 ---
df["order_date"] = pd.to_datetime(
    df["order_date"],
    errors="coerce"
) #convert the "order_date" column to a datetime format, coercing any invalid dates to not a time because it is important to have a consistent date format for analysis. Coercing invalid dates to NaT allows us to handle them appropriately, such as filtering them out or imputing missing values later on.
print("Dates converted to NaT:")
print(df["order_date"].isnull().sum())
df["unit_price"] = df["unit_price"].str.replace(
    "$",
    "",
    regex=False
) # is used to remove the dollar sign from the "unit_price" column, allowing us to convert the values to a numeric format for analysis. The regex=False argument ensures that the dollar sign is treated as a literal character rather than a regular expression pattern.Which makes the data easier to work with and perform calculations on, such as calculating revenue or analyzing price trends.
df["unit_price"] = df["unit_price"].str.replace(
    ",",
    "",
    regex=False #regex=False is used to treat the string as a literal string rather than a regex pattern
)
df["unit_price"] = df["unit_price"].astype(float)
df["quantity_sold"] = df["quantity_sold"].astype(int)
df["revenue"] = (
    df["unit_price"] * df["quantity_sold"]
).round(2) # similar to above, this line calculates the revenue for each row by multiplying the unit price by the quantity sold and rounding the result to two decimal places. This is important for financial analysis and reporting, as it provides a clear understanding of the revenue generated from each sale.
print(df.dtypes)

# --- Exercise 5 ---
print("Duplicate rows:")
print(df.duplicated().sum()) #print the number of duplicate rows
df = df.drop_duplicates()
print("Shape after removing duplicates:") # prints into the console the shape of the dataframe after removing duplicates so the data is more clean
print(df.shape)

# --- Exercise 6 ---
print(df.describe()) #tells me the statistics of the dataframe before removing quantity 9999
df = df[df["quantity_sold"] != 9999]
print("Statistics after removing quantity 9999:")
print(df.describe())

# --- Exercise 7 ---
df.to_csv("data/clean_sales.csv", index=False) # save the cleaned DataFrame to a CSV file so that it can be easily accessed and used for further analysis or reporting. The index=False argument ensures that the index column is not included in the saved CSV file, keeping the data clean and organized.
clean_df = pd.read_csv("data/clean_sales.csv")
print("Reloaded without parse_dates:")
clean_df.info() # makes sure that the data types are correct and that the data is in a usable format for analysis. It also allows us to verify that the cleaning process was successful and that the data is ready for further analysis or reporting.
clean_df = pd.read_csv("data/clean_sales.csv",parse_dates=["order_date"])
print("Reloaded with parse_dates:")
clean_df.info()