import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import json
import time


# Base URL used to convert relative book links into full URLs
BASE_URL = "https://books.toscrape.com/catalogue/"

# First catalogue page where scraping starts
START_URL = "https://books.toscrape.com/catalogue/page-1.html"

# Request headers to mimic a real browser
HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) "
        "AppleWebKit/605.1.15 (KHTML, like Gecko) "
        "Version/17.0 Mobile/15E148 Safari/604.1"
    )
}


def get_html(url):
    """
    FUNCTION: get_html

    Type:
        Sends an HTTP request to a given URL and parses the HTML response.

    Returns:
        BeautifulSoup object if the request is successful,
        otherwise returns None.

    Purpose:
        Centralized function for making requests and parsing HTML pages.
    """

    try:
        response = requests.get(url, headers=HEADERS, timeout=10)
        response.raise_for_status()
        return BeautifulSoup(response.content, "lxml")

    except requests.RequestException as e:
        print(f"Http Error: {e}")
        return None


def parse_book_page(url):
    """
    FUNCTION: parse_book_page

    Type:
        Extracts detailed information from a single book page.

    Parameters:
        url (str): The full URL of the book page.

    Returns:
        dict: Dictionary containing extracted book data.

    Extracted Data:
        - Book name
        - Price
        - Description
        - Product table information
    """

    soup = get_html(url)

    if soup is None:
        return None

    name = soup.select_one("h1").text.strip()
    price = soup.select_one("p.price_color").text.strip()

    description_tag = soup.select_one("#product_description ~ p")
    description = description_tag.text.strip() if description_tag else None

    book_data = {
        "name": name,
        "price": price,
        "description": description
    }

    rows = soup.select("table.table.table-striped tr")

    for row in rows:
        key = row.select_one("th").text.strip()
        value = row.select_one("td").text.strip()
        book_data[key] = value

    return book_data


def parse_list_page(soup):
    """
    FUNCTION: parse_list_page

    Type:
        Extracts all book URLs from a catalogue listing page.

    Parameters:
        soup (BeautifulSoup): Parsed HTML of the catalogue page.

    Returns:
        list: A list of full URLs for each book on the page.
    """

    books = soup.find_all("article", class_="product_pod")

    urls = []

    for book in books:

        tag = book.select_one("h3 a")
        relative_url = tag.get("href") if tag else None

        full_url = urljoin(BASE_URL, relative_url)

        urls.append(full_url)

    return urls


def get_next_page(soup, current_url):
    """
    FUNCTION: get_next_page

    Type:
        Detects the pagination link for the next catalogue page.

    Parameters:
        soup (BeautifulSoup): Parsed HTML of the current page.
        current_url (str): Current page URL.

    Returns:
        str or None:
            The URL of the next page if it exists,
            otherwise returns None.
    """

    next_tag = soup.select_one("li.next a")

    if next_tag:
        return urljoin(current_url, next_tag["href"])

    return None


def main():
    """
    Entry point of the scraper.
    """

    url = START_URL

    while url:

        print(f"\nScraping page: {url}\n")

        soup = get_html(url)

        if soup is None:
            break

        book_urls = parse_list_page(soup)

        for book_url in book_urls:

            data = parse_book_page(book_url)

            if data:
                print(data['name'])
                print(data['price'])
                print(data['Product Type'])
                print(f"\n{data['description']}\n")
                print(data['Availability'])
                print("-" * 145)

            time.sleep(0.3)

        url = get_next_page(soup, url)

    # Optional: Save to JSON file
    # with open("books.json", "w", encoding="utf-8") as f:
    #     json.dump(books, f, indent=4)


if __name__ == "__main__":
    main()