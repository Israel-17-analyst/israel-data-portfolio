import requests
from bs4 import BeautifulSoup
import pandas as pd

BASE_URL = "https://books.toscrape.com"
rating_map = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}

# Mimics a real browser request — prevents 403 blocks from some servers
HEADERS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}

# ─────────────────────────────────────────────
# STEP 1: Discover ALL category URLs from the
# site's own sidebar — no hardcoding, no guessing
# ─────────────────────────────────────────────
def get_category_urls():
    print("Discovering categories from site sidebar...\n")
    response = requests.get(f"{BASE_URL}/index.html", headers=HEADERS)
    if response.status_code != 200:
        print(f"ERROR: Could not reach site. Status: {response.status_code}")
        return []

    soup = BeautifulSoup(response.text, "html.parser")

    # Category links live inside the sidebar nav list
    sidebar = soup.find("ul", class_="nav-list")
    if not sidebar:
        print("ERROR: Could not find category sidebar.")
        return []

    categories = []
    for link in sidebar.find_all("a"):
        href = link["href"].strip()
        name = link.text.strip()

        # Skip the top-level "Books" link — it's not a real category
        if href == "catalogue/category/books_1/index.html":
            continue

        full_url = f"{BASE_URL}/{href}"
        categories.append((name, full_url))

    print(f"Found {len(categories)} categories.\n")
    return categories


# ─────────────────────────────────────────────
# STEP 2: Scrape all books from a single category
# handles pagination automatically
# ─────────────────────────────────────────────
def scrape_category(category_name, base_url):
    books = []
    page_num = 1

    while True:
        if page_num == 1:
            url = base_url
        else:
            url = base_url.replace("index.html", f"page-{page_num}.html")

        response = requests.get(url, headers=HEADERS)

        # Debug line — shows you exactly which URLs succeed or fail
        print(f"  [{response.status_code}] {url}")

        if response.status_code != 200:
            break  # No more pages in this category

        soup = BeautifulSoup(response.text, "html.parser")
        page_books = soup.find_all("article", class_="product_pod")

        if not page_books:
            break  # Empty page — stop paginating

        for book in page_books:
            title = book.h3.a["title"]

            # Strip all non-numeric characters except decimal point
            raw_price = book.find("p", class_="price_color").text.strip()
            price = ''.join(c for c in raw_price if c.isdigit() or c == '.')

            rating_word = book.find("p", class_="star-rating")["class"][1]
            rating = rating_map.get(rating_word, 0)

            in_stock = "In stock" in book.find("p", class_="instock availability").text

            books.append({
                "Title": title,
                "Category": category_name,
                "Price (£)": float(price),
                "Rating (1-5)": rating,
                "In Stock": in_stock
            })

        print(f"    → Page {page_num}: {len(page_books)} books scraped")
        page_num += 1

    return books


# ─────────────────────────────────────────────
# STEP 3: Run everything
# ─────────────────────────────────────────────
def main():
    print("=" * 55)
    print("  BOOKS.TOSCRAPE.COM — FULL MULTI-CATEGORY SCRAPER")
    print("=" * 55 + "\n")

    # Discover categories dynamically
    categories = get_category_urls()
    if not categories:
        print("No categories found. Exiting.")
        return

    all_books = []

    for category_name, category_url in categories:
        print(f"Scraping: {category_name}")
        books = scrape_category(category_name, category_url)
        all_books.extend(books)
        print(f"  ✓ {len(books)} books from {category_name}\n")

    # Build dataframe
    df = pd.DataFrame(all_books)

    # Summary
    print("=" * 55)
    print(f"SCRAPING COMPLETE")
    print(f"Total books scraped : {len(df)}")
    print(f"Total categories    : {df['Category'].nunique()}")
    print(f"Average price (£)   : {df['Price (£)'].mean():.2f}")
    print(f"Average rating      : {df['Rating (1-5)'].mean():.2f}")
    print("=" * 55 + "\n")

    # Save output as CSV
    output_file = "Books_All_Categories.csv"
    df.to_csv(output_file, index=False)
    print(f"File saved: {output_file}")
    print(f"Shape: {df.shape[0]} rows × {df.shape[1]} columns")


if __name__ == "__main__":
    main()