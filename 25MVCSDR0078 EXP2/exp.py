import pandas as pd
import numpy as np

# Load dataset
df = pd.read_csv("retail_sales.csv")

print("ORIGINAL DATA")
print(df)

# Inspect dataset
print("\nDATASET INFORMATION")
print(df.info())

print("\nMISSING VALUES")
print(df.isnull().sum())

# Handle duplicate records
print("\nDUPLICATE RECORDS")
print(df.duplicated().sum())

df = df.drop_duplicates()

# Correct data types
df["date"] = pd.to_datetime(df["date"], errors="coerce")

df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")

df["unit_price"] = pd.to_numeric(df["unit_price"], errors="coerce")

# Handle missing values
df["quantity"] = df["quantity"].fillna(df["quantity"].median())

df["unit_price"] = df["unit_price"].fillna(df["unit_price"].median())

df["city"] = df["city"].fillna("Unknown")

# Remove records with invalid dates
df = df.dropna(subset=["date"])


# Calculate total sales
df["total_sales"] = df["quantity"] * df["unit_price"]

print("\nCLEANED DATA")
print(df)