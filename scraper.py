import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "https://books.toscrape.com"
page = requests.get(url)
soup = BeautifulSoup(page.content, "html.parser")

books = []
for item in soup.find_all("article"):
    title = item.h3.a["title"]
    price = item.find("p", class_="price_color").text
    books.append({"title": title, "price": price})

df = pd.DataFrame(books)
df.to_csv("books.csv", index=False)
print("Done! Saved", len(df), "books to books.csv")
print(df.head())