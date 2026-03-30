from scraper.browser import BrowserManager
from parser.instruction_parser import InstructionParser
from extractor.data_extractor import DataExtractor
from healer.healing_engine import HealingEngine
from healer.selector_store import SelectorStore
from healer.dom_diff import DOMDiff
from bs4 import BeautifulSoup


class AgentController:
    def __init__(self):
        self.parser = InstructionParser()
        self.extractor = DataExtractor()
        self.selector_store = SelectorStore()
        self.healer = HealingEngine(self.selector_store)
        self.dom_diff = DOMDiff()

    def run(self, url: str, instruction: str):
        browser = BrowserManager(headless=True)
        browser.start()

        try:
            # Step 1: Load page
            browser.open_page(url)
            html = browser.get_html()

            # Step 2: DOM diffing
            diff_result = self.dom_diff.compare(url, html)

            # Step 3: Parse instruction
            parsed = self.parser.parse(instruction)

            # Step 4: Extract
            data = self.extractor.extract(html, parsed)

            # Step 5: Heal if needed
            if self.healer.detect_failure(data):
                soup = BeautifulSoup(html, "lxml")
                data, strategy = self.healer.heal(
                    self.extractor, soup, parsed, url
                )
            else:
                strategy = "primary"

            return {
                "status": "success",
                "strategy_used": strategy,
                "dom_change": diff_result,
                "count": len(data),
                "data": data[:50]
            }

        except Exception as e:
            return {
                "status": "error",
                "message": str(e)
            }

        finally:
            browser.close()