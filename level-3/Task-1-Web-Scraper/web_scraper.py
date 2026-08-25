import csv
import requests
from bs4 import BeautifulSoup

# URL of the website to scrape
URL = "http://books.toscrape.com/"

# Word to number mapping for ratings
RATING_MAP = {
    "One": "1 Star",
    "Two": "2 Stars",
    "Three": "3 Stars",
    "Four": "4 Stars",
    "Five": "5 Stars"
}

def scrape_books():
    headers = {"User-Agent": "Mozilla/5.0"}
    response = requests.get(URL, headers=headers)
    
    if response.status_code != 200:
        print(f"Failed to fetch webpage. Status code: {response.status_code}")
        return

    soup = BeautifulSoup(response.text, "html.parser")
    books = soup.find_all("article", class_="product_pod")
    
    extracted_data = []

    for book in books:
        # Extract Book Name
        name = book.h3.a["title"]
        
        # Extract Price
        price = book.find("p", class_="price_color").text.strip()
        
        # Extract Rating
        rating_class = book.find("p", class_="star-rating")["class"]
        # rating_class returns ['star-rating', 'Three']
        rating_word = rating_class[1] if len(rating_class) > 1 else "Unknown"
        rating = RATING_MAP.get(rating_word, "No Rating")

        extracted_data.append({
            "Name": name,
            "Price": price,
            "Rating": rating
        })

    # Save to CSV
    output_file = "scraped_books_data.csv"
    with open(output_file, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=["Name", "Price", "Rating"])
        writer.writeheader()
        writer.writerows(extracted_data)

    print(f"Successfully scraped {len(extracted_data)} books and saved to '{output_file}'.\n")
    
    # Print output in terminal
    for item in extracted_data[:5]:  # Preview first 5 items
        print(f"Name: {item['Name']}\nPrice: {item['Price']}\nRating: {item['Rating']}\n" + "-"*40)

if __name__ == "__main__":
    scrape_books()