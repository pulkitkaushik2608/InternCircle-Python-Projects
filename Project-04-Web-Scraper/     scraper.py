import requests
from bs4 import BeautifulSoup

def scrape_quotes():
    url = "https://quotes.toscrape.com/"
    try:
        response = requests.get(url, timeout=15)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")
        for i, item in enumerate(soup.select(".quote")[:10], 1):
            quote = item.select_one(".text")
            author = item.select_one(".author")
            if quote and author:
                print(f"{i}. {quote.get_text(strip=True)} — {author.get_text(strip=True)}")
    except requests.RequestException as error:
        print("Request failed:", error)

def scrape_headlines():
    url = "https://www.bbc.com/news"
    try:
        response = requests.get(url, headers={"User-Agent": "StudentLearningScraper/1.0"}, timeout=15)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")
        headings = list(dict.fromkeys(h.get_text(" ", strip=True) for h in soup.find_all(["h2", "h3"])))
        for i, heading in enumerate([h for h in headings if h][:10], 1): print(f"{i}. {heading}")
    except requests.RequestException as error:
        print("Request failed:", error)

while True:
    print("\n1 Headlines  2 Practice quotes  3 Exit")
    choice = input("Choose: ").strip()
    if choice == "1": scrape_headlines()
    elif choice == "2": scrape_quotes()
    elif choice == "3": break
    else: print("Invalid choice.")
