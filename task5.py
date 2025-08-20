import requests
from bs4 import BeautifulSoup
import pandas as pd

# Target website
BASE_URL = "https://books.toscrape.com/"

# Get HTML content
response = requests.get(BASE_URL)
soup = BeautifulSoup(response.content, "html.parser")

# Empty list to store data
books = []

# Find all product pods
for book in soup.find_all("article", class_="product_pod"):
    title = book.h3.a["title"]
    price = book.find("p", class_="price_color").text
    rating_class = book.find("p", class_="star-rating")["class"][1]  # e.g., "Three"

    books.append({
        "Title": title,
        "Price": price,
        "Rating": rating_class
    })

# Convert to DataFrame
df = pd.DataFrame(books)

# Save to CSV
df.to_csv("books.csv", index=False)

print("✅ Scraping complete! Data saved to 'books.csv'")
