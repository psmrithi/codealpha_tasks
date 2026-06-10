import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("books.csv")
df["price"] = df["price"].str.replace("£", "").astype(float)

# --- Chart 1: Top 10 Most Expensive Books ---
top10 = df.nlargest(10, "price")
plt.figure(figsize=(10, 5))
plt.bar(top10["title"].str[:20], top10["price"], color="steelblue")
plt.xticks(rotation=45, ha="right")
plt.title("Top 10 Most Expensive Books")
plt.ylabel("Price (£)")
plt.tight_layout()
plt.savefig("chart1_top10.png")
plt.show()

# --- Chart 2: Price Distribution ---
plt.figure(figsize=(8, 5))
plt.hist(df["price"], bins=8, color="coral", edgecolor="white")
plt.title("Price Distribution of Books")
plt.xlabel("Price (£)")
plt.ylabel("Number of Books")
plt.tight_layout()
plt.savefig("chart2_distribution.png")
plt.show()

# --- Chart 3: Boxplot ---
plt.figure(figsize=(6, 5))
plt.boxplot(df["price"])
plt.title("Boxplot of Book Prices")
plt.ylabel("Price (£)")
plt.tight_layout()
plt.savefig("chart3_boxplot.png")
plt.show()

print("All 3 charts saved to Desktop!")