# Python Web Scraper – Books to Scrape

A Python web scraper that crawls a multi-page catalogue and extracts detailed information about books from each product page.

This project demonstrates how to build a structured web scraper using **Requests** and **BeautifulSoup**, including pagination handling, relative URL resolution, and modular scraping functions.

---

## Project Overview

The scraper navigates through the catalogue pages of the Books to Scrape website and performs the following steps:

1. Requests the catalogue page
2. Extracts all product URLs on that page
3. Visits each product page
4. Extracts detailed information about the book
5. Moves to the next page using the pagination link
6. Continues until no more pages are available

The script prints the extracted data to the terminal and can optionally save the results to a JSON file.

---

## Data Extracted

For each book, the scraper extracts:

- Book name
- Price
- Product type
- Availability
- Description
- Additional metadata from the product information table

Example output:

```
A Light in the Attic
£51.77
Books

It's hard to imagine a world without A Light in the Attic...

In stock (22 available)
---------------------------------------------------------------------------------------------------------------------------------
```

---

## Technologies Used

- Python
- Requests
- BeautifulSoup
- lxml parser
- urllib.parse (for URL handling)

---

## Project Structure

```
scraper.py
README.md
```

Key functions in the script:

| Function | Purpose |
|--------|--------|
| `get_html()` | Sends HTTP request and parses HTML |
| `parse_list_page()` | Extracts product URLs from catalogue pages |
| `parse_book_page()` | Extracts book details from product pages |
| `get_next_page()` | Detects pagination link |
| `main()` | Controls the scraping workflow |

---

## Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/books-scraper.git
cd books-scraper
```

Install dependencies:

```bash
pip install requests beautifulsoup4 lxml
```

---

## Usage

Run the scraper:

```bash
python scraper.py
```

The script will start crawling the catalogue pages and printing the scraped book information to the terminal.

---

## Optional: Save Results

You can enable JSON export by uncommenting the section in the script:

```python
with open("books.json", "w", encoding="utf-8") as f:
    json.dump(books, f, indent=4)
```

This will save the scraped data into a structured JSON file.

---

## Features Demonstrated

- Pagination scraping
- Modular scraping functions
- Handling relative URLs with `urljoin`
- Request headers to mimic a browser
- Error handling for HTTP requests
- Polite request delays to avoid overloading servers

---

## Learning Goals

This project was built to practice:

- Web scraping fundamentals
- Writing clean and modular Python scripts
- Extracting structured data from HTML
- Navigating multi-page websites programmatically

---

## Future Improvements

Possible enhancements include:

- Exporting data to CSV
- Implementing asynchronous scraping for faster execution
- Adding retry logic for failed requests
- Logging instead of print statements
- Packaging the scraper as a CLI tool

---

## Disclaimer

This project is for **educational purposes only**.  
Always review a website’s **robots.txt and terms of service** before scraping.

---

Built with Python to practice web scraping and data extraction workflows.
