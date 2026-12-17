import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("books_data.csv")

# Convert Price into numeric
df["Price"] = (
    df["Price"]
    .astype(str)
    .str.replace(r"[^0-9.]", "", regex=True)
    .astype(float)
)

# Graph 1: Rating Distribution
plt.figure(figsize=(8, 5))
df["Rating"].value_counts().reindex(
    ["One", "Two", "Three", "Four", "Five"]
).plot(kind="bar")

plt.title("Book Rating Distribution")
plt.xlabel("Rating")
plt.ylabel("Number of Books")
plt.tight_layout()
plt.savefig("rating_distribution.png")


# Graph 2: Top 10 Expensive Books
plt.figure(figsize=(12, 6))
top_books = df.nlargest(10, "Price")

plt.barh(top_books["Title"], top_books["Price"])
plt.title("Top 10 Expensive Books")
plt.xlabel("Price (£)")
plt.gca().invert_yaxis()
plt.tight_layout()
plt.savefig("top_expensive_books.png")


# Graph 3: Book Price Distribution
plt.figure(figsize=(8, 5))
plt.hist(df["Price"], bins=20)

plt.title("Book Price Distribution")
plt.xlabel("Book Price (£)")
plt.ylabel("Number of Books")
plt.tight_layout()
plt.savefig("price_distribution.png")


# Show all graphs together
plt.show()

print("All 3 graphs created successfully!")