import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import time
import pandas as pd

# Starting website URL
url = "https://books.toscrape.com/"

# Store all books
all_books = []

# Page counter
page_number = 1

# Continue until there are no more pages
while url:

    print(f"\nScraping Page: {page_number}")

    # Send request
    response = requests.get(url, timeout=15)
    response.raise_for_status()

    # Parse HTML
    soup = BeautifulSoup(response.text, "html.parser")

    # Find all books on current page
    books = soup.find_all(
        "article",
        class_="product_pod"
    )

    # Extract book information
    for book in books:

        title = book.h3.a["title"]

        price = book.find(
            "p", class_="price_color"
        ).text

        rating = book.find(
            "p", class_="star-rating"
        )["class"][1]

        availability = book.find(
            "p", class_="instock availability"
        ).text.strip()

        all_books.append({
            "Title": title,
            "Price": price,
            "Rating": rating,
            "Availability": availability
        })

    print("Books on this page:", len(books))
    print("Total books collected:", len(all_books))

    # Find Next button
    next_button = soup.find(
        "li", class_="next"
    )

    # Move to next page
    if next_button:

        next_link = next_button.a["href"]

        url = urljoin(url, next_link)

        page_number += 1

        # Wait before next request
        time.sleep(1)

    else:
        url = None

# Final result
print("\n----------------------------")
print("SCRAPING COMPLETED!")
print("Total pages:", page_number)
print("Total books:", len(all_books))
# Convert list into DataFrame
df = pd.DataFrame(all_books)

# Save data into CSV
df.to_csv("books_data.csv", index=False)

# Display first 5 records
print("\nFirst 5 Books:")
print(df.head())

# Display dataset information
print("\nDataset Information:")
print(df.info())

print("\nCSV file saved successfully!")