from scraper.browser import BrowserManager
from parser.instruction_parser import InstructionParser
from extractor.data_extractor import DataExtractor


def test_extractor():
    url = "https://books.toscrape.com/"

    browser = BrowserManager(headless=True)
    browser.start()

    parser = InstructionParser()
    extractor = DataExtractor()

    try:
        browser.open_page(url)
        html = browser.get_html()

        instruction = parser.parse("extract all prices")

        data = extractor.extract(html, instruction)

        print("\nExtracted Data:")
        for item in data[:10]:
            print(item)

    finally:
        browser.close()


if __name__ == "__main__":
    test_extractor()