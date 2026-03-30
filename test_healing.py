from scraper.browser import BrowserManager
from parser.instruction_parser import InstructionParser
from extractor.data_extractor import DataExtractor
from healer.healing_engine import HealingEngine
from bs4 import BeautifulSoup


def test_healing():
    url = "https://books.toscrape.com/"

    browser = BrowserManager(headless=True)
    browser.start()

    parser = InstructionParser()
    extractor = DataExtractor()
    healer = HealingEngine()

    try:
        browser.open_page(url)
        html = browser.get_html()

        instruction = parser.parse("extract all prices")

        soup = BeautifulSoup(html, "lxml")

        data = extractor.extract(html, instruction)

        if healer.detect_failure(data):
            print("Initial extraction failed. Healing...")
            data, strategy = healer.heal(extractor, soup, instruction)
            print("Recovered using:", strategy)

        print("\nFinal Data Sample:")
        for item in data[:10]:
            print(item)

    finally:
        browser.close()


if __name__ == "__main__":
    test_healing()