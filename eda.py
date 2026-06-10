import pandas as pd
import matplotlib.pyplot as plt

# Load your scraped data
df = pd.read_csv("books.csv")

# Clean the price column (remove £ symbol)
df["price"] = df["price"].str.replace("£", "").astype(float)

# --- Explore the data ---
print("=== SHAPE (rows, columns) ===")
print(df.shape)

print("\n=== FIRST 5 ROWS ===")
print(df.head())

print("\n=== DATA TYPES ===")
print(df.dtypes)

print("\n=== BASIC STATISTICS ===")
print(df.describe())

print("\n=== MISSING VALUES ===")
print(df.isnull().sum())

print("\n=== KEY INSIGHTS ===")
print("Average price: £", round(df["price"].mean(), 2))
print("Cheapest book: £", df["price"].min())
print("Most expensive: £", df["price"].max())
print("Books under £30:", len(df[df["price"] < 30]))
print("Books above £50:", len(df[df["price"] > 50]))