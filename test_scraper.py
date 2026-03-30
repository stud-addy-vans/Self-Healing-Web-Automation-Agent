from scraper.browser import BrowserManager


def test():
    url = "https://books.toscrape.com/"

    browser = BrowserManager(headless=False)
    browser.start()

    try:
        browser.open_page(url)
        browser.scroll_page()

        html = browser.get_html()

        print("HTML length:", len(html))
        print(html[:500])  # preview

    finally:
        browser.close()


if __name__ == "__main__":
    test()