from scraper.browser import BrowserManager
from scraper.actions import ActionEngine


def test_actions():
    url = "https://books.toscrape.com/"

    browser = BrowserManager(headless=False)
    browser.start()

    actions = ActionEngine(browser)

    try:
        browser.open_page(url)

        # Scroll like a human
        actions.scroll_to_bottom()

        # Click a category (example)
        actions.click_by_text("Travel")

        actions.wait(2)

        html = browser.get_html()
        print("After click HTML length:", len(html))

    finally:
        browser.close()


if __name__ == "__main__":
    test_actions()