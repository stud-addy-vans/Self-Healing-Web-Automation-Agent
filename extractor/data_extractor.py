from bs4 import BeautifulSoup
import re


class DataExtractor:
    def __init__(self):
        pass

    def extract(self, html: str, instruction: dict):
        soup = BeautifulSoup(html, "lxml")

        target = instruction.get("target")
        pattern = instruction.get("pattern")

        if pattern == "currency":
            return self._extract_prices(soup)

        elif target == "title":
            return self._extract_titles(soup)

        elif target == "link":
            return self._extract_links(soup)

        elif target == "rating":
            return self._extract_ratings(soup)

        return []

    # -----------------------------
    # PRICE EXTRACTION
    # -----------------------------
    def _extract_prices(self, soup):
        price_pattern = re.compile(r"(₹|\$|£)\s?\d+(\.\d{1,2})?")

        prices = []

        for text in soup.stripped_strings:
            if price_pattern.search(text):
                prices.append(text)

        return self._clean_results(prices)

    # -----------------------------
    # TITLE EXTRACTION
    # -----------------------------
    def _extract_titles(self, soup):
        titles = []

        # Common tags for titles
        for tag in soup.find_all(["h1", "h2", "h3", "a"]):
            text = tag.get_text(strip=True)
            if len(text) > 5:
                titles.append(text)

        return self._clean_results(titles)

    # -----------------------------
    # LINK EXTRACTION
    # -----------------------------
    def _extract_links(self, soup):
        links = []

        for tag in soup.find_all("a", href=True):
            links.append(tag["href"])

        return self._clean_results(links)

    # -----------------------------
    # RATING EXTRACTION
    # -----------------------------
    def _extract_ratings(self, soup):
        ratings = []

        # Example: "star-rating Three"
        for tag in soup.find_all(class_=re.compile("star-rating")):
            ratings.append(tag.get("class"))

        return ratings

    # -----------------------------
    # CLEANING
    # -----------------------------
    def _clean_results(self, data):
        cleaned = list(set(data))  # remove duplicates
        return cleaned[:50]  # limit size