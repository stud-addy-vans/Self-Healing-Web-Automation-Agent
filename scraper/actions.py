import time
import random


class ActionEngine:
    def __init__(self, browser):
        self.browser = browser

    def human_delay(self, min_delay=0.5, max_delay=1.5):
        time.sleep(random.uniform(min_delay, max_delay))

    def click(self, selector: str):
        self.human_delay()
        self.browser.page.click(selector)

    def type(self, selector: str, text: str):
        self.human_delay()
        for char in text:
            self.browser.page.type(selector, char)
            time.sleep(random.uniform(0.05, 0.15))

    def press_enter(self, selector: str):
        self.browser.page.press(selector, "Enter")

    def scroll_to_bottom(self, step=2000):
        page = self.browser.page
        previous_height = None

        while True:
            current_height = page.evaluate("document.body.scrollHeight")
            if previous_height == current_height:
                break

            page.mouse.wheel(0, step)
            self.human_delay(1, 2)
            previous_height = current_height

    def click_by_text(self, text: str):
        """
        More robust than CSS selectors
        """
        self.human_delay()
        self.browser.page.locator(f"text={text}").click()

    def wait(self, seconds: float):
        time.sleep(seconds)