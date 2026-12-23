
import pandas as pd
import matplotlib.pyplot as plt

# 1. Load Dataset
books = pd.read_csv("bestsellers with categories.csv")

# 2. Display Dataset Information
print("\nFirst 5 Rows:")
print(books.head())

print("\nDataset Information:")
print(books.info())

print("\nDataset Shape:")
print(books.shape)

print("\nColumn Names:")
print(books.columns)

# 3. Highest Rated Books
print("\nHighest Rated Books:")

highest_rating = books["User Rating"].max()

print("Highest Rating:", highest_rating)

best_books = books[books["User Rating"] == highest_rating]

print(best_books[["Name", "Author", "User Rating"]])

# 4. Most Expensive Book
print("\nMost Expensive Book:")

highest_price = books["Price"].max()

print("Highest Price:", highest_price)

expensive_books = books[books["Price"] == highest_price]

print(expensive_books[["Name", "Author", "Price"]])

# 5. Average Book Price
average_price = books["Price"].mean()

print("\nAverage Book Price:", average_price)

# 6. Books by Genre
print("\nBooks by Genre:")

genre_count = books["Genre"].value_counts()

print(genre_count)

plt.figure(figsize=(8, 5))

genre_count.plot(
    kind="bar",
    color=["skyblue", "orange"],
    edgecolor="black"
)

plt.title("Amazon Bestselling Books by Genre")
plt.xlabel("Book Genre")
plt.ylabel("Number of Books")

plt.xticks(rotation=0)
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()
plt.show()

# 7. Top 10 Most Reviewed Books
print("\nTop 10 Most Reviewed Books:")

top_books = books.drop_duplicates(subset="Name").sort_values(
    by="Reviews",
    ascending=False
).head(10)

print(top_books[["Name", "Author", "Reviews", "Genre"]].to_string(index=False))

# 8. Top 10 Authors with Most Books
print("\nTop 10 Authors with Most Books:")

top_authors = books["Author"].value_counts().head(10)

print(top_authors)

plt.figure(figsize=(10, 5))

top_authors.plot(
    kind="bar",
    color="purple",
    edgecolor="black"
)

plt.title("Top 10 Authors with Most Books")
plt.xlabel("Authors")
plt.ylabel("Number of Books")

plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.show()

# 9. Average Price by Genre
print("\nAverage Price by Genre:")

genre_price = books.groupby("Genre")["Price"].mean()

print(genre_price)

plt.figure(figsize=(8, 5))

genre_price.plot(
    kind="bar",
    color=["skyblue", "orange"],
    edgecolor="black"
)

plt.title("Average Book Price by Genre")
plt.xlabel("Genre")
plt.ylabel("Average Price ($)")

plt.xticks(rotation=0)
plt.tight_layout()
plt.show()

# 10. Books Published by Genre Each Year
print("\nBooks Published by Genre Each Year:")

year_genre = books.groupby(["Year", "Genre"]).size().unstack()

print(year_genre)

year_genre.plot(
    kind="bar",
    figsize=(10, 5),
    color=["skyblue", "orange"],
    edgecolor="black"
)

plt.title("Fiction vs Non Fiction Books (2009–2019)")
plt.xlabel("Year")
plt.ylabel("Number of Books")

plt.xticks(rotation=0)
plt.legend(title="Genre")
plt.tight_layout()
plt.show()

# 11. Top 10 Authors by Average Rating
print("\nTop 10 Authors by Average Rating:")

author_rating = books.groupby("Author").agg(
    Average_Rating=("User Rating", "mean"),
    Total_Books=("Name", "count")
)

top_rated_authors = author_rating[
    author_rating["Total_Books"] >= 2
].sort_values(
    by="Average_Rating",
    ascending=False
).head(10)

print(top_rated_authors)

top_rated_authors["Average_Rating"].plot(
    kind="bar",
    figsize=(10, 5),
    color="lightgreen",
    edgecolor="black"
)

plt.title("Top 10 Authors by Average Rating")
plt.xlabel("Authors")
plt.ylabel("Average Rating")

plt.xticks(rotation=45, ha="right")
plt.ylim(0, 5)
plt.tight_layout()
plt.show()

# 12. Average Book Price by Year
print("\nAverage Book Price by Year:")

year_price = books.groupby("Year")["Price"].mean()

print(year_price)

plt.figure(figsize=(10, 5))

year_price.plot(
    kind="line",
    marker="o",
    color="purple"
)

plt.title("Average Book Price Over the Years")
plt.xlabel("Year")
plt.ylabel("Average Price ($)")

plt.grid(True)
plt.tight_layout()
plt.show()
