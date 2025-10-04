import os
import csv
from bs4 import BeautifulSoup

data_dir = "scraping/data"
output_csv = "scraping/amazon_laptops.csv"

rows = []

for filename in os.listdir(data_dir):
    if filename.endswith(".html"):
        with open(os.path.join(data_dir, filename), encoding="utf-8") as f:
            soup = BeautifulSoup(f, "html.parser")
            cards = soup.find_all("div", class_="puis-card-container")
            for card in cards:
                # Title
                title_elem = card.find("h2", class_="a-size-medium")
                title = title_elem.get_text(strip=True) if title_elem else ""

                # Price (prefer "a-offscreen" which gives full formatted price)
                price_elem = card.find("span", class_="a-offscreen")
                price = price_elem.get_text(strip=True) if price_elem else ""

                # Link
                link_elem = card.find("a", class_="a-link-normal s-line-clamp-2")
                if not link_elem:
                    # fallback to first product link
                    link_elem = card.find("a", class_="a-link-normal")
                link = "https://www.amazon.in" + link_elem["href"] if link_elem and link_elem.has_attr("href") else ""

                if title and price and link:
                    rows.append([title, price, link])

# Save CSV
with open(output_csv, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["Title", "Price", "Link"])
    writer.writerows(rows)

print(f"Extracted {len(rows)} products to {output_csv}")
