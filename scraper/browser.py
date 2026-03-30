from playwright.sync_api import sync_playwright
import time


class BrowserManager:
    def __init__(self, headless: bool = True):
        self.headless = headless
        self.playwright = None
        self.browser = None
        self.page = None

    def start(self):
        self.playwright = sync_playwright().start()
        self.browser = self.playwright.chromium.launch(headless=self.headless)
        self.page = self.browser.new_page()

    def open_page(self, url: str):
        self.page.goto(url, timeout=60000)
        self.page.wait_for_load_state("networkidle")

    def scroll_page(self, scroll_pause: float = 1.0, max_scrolls: int = 10):
        """
        Simulates human-like scrolling to load lazy content
        """
        for _ in range(max_scrolls):
            self.page.mouse.wheel(0, 2000)
            time.sleep(scroll_pause)

    def wait_for_selector(self, selector: str, timeout: int = 5000):
        try:
            self.page.wait_for_selector(selector, timeout=timeout)
            return True
        except:
            return False

    def click(self, selector: str):
        self.page.click(selector)

    def type(self, selector: str, text: str):
        self.page.fill(selector, text)

    def get_html(self) -> str:
        return self.page.content()

    def close(self):
        if self.browser:
            self.browser.close()
        if self.playwright:
            self.playwright.stop()