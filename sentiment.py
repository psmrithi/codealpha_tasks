from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
import pandas as pd
import matplotlib.pyplot as plt

# Sample reviews dataset
reviews = [
    "This book is absolutely amazing, I loved every page!",
    "Terrible waste of money, very disappointed.",
    "It was okay, nothing special.",
    "Best book I have ever read, highly recommend!",
    "Boring and too long, could not finish it.",
    "Wonderful story, made me cry happy tears!",
    "Not great, not terrible. Just average.",
    "Fantastic writing, incredible characters!",
    "I regret buying this, complete rubbish.",
    "A masterpiece, everyone should read this!"
]

# Run sentiment analysis
analyzer = SentimentIntensityAnalyzer()

def get_sentiment(text):
    score = analyzer.polarity_scores(text)
    if score["compound"] >= 0.05:
        return "Positive"
    elif score["compound"] <= -0.05:
        return "Negative"
    else:
        return "Neutral"

df = pd.DataFrame({"review": reviews})
df["sentiment"] = df["review"].apply(get_sentiment)

print("=== SENTIMENT RESULTS ===")
print(df)
print("\n=== SUMMARY ===")
print(df["sentiment"].value_counts())

# Save results to CSV
df.to_csv("sentiment_results.csv", index=False)

# Chart
colors = {"Positive": "green", "Negative": "red", "Neutral": "gray"}
counts = df["sentiment"].value_counts()
plt.figure(figsize=(6, 5))
plt.bar(counts.index, counts.values, color=[colors[s] for s in counts.index])
plt.title("Sentiment Distribution of Book Reviews")
plt.ylabel("Number of Reviews")
plt.tight_layout()
plt.savefig("chart4_sentiment.png")
plt.show()

print("\nDone! Results saved to sentiment_results.csv")