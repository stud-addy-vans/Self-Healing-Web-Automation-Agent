class HealingEngine:
    def __init__(self, selector_store):
        self.selector_store = selector_store
        self.strategies = ["pattern", "text", "structure"]

    def detect_failure(self, data):
        return not data or len(data) < 3

    def heal(self, extractor, soup, instruction, url):
        """
        Smart healing with scoring
        """

        # 🔥 Step 1: Try best known strategy first
        best_strategy = self.selector_store.get_best_strategy(url)

        if best_strategy:
            data = self._run_strategy(best_strategy, extractor, soup, instruction)
            if not self.detect_failure(data):
                self.selector_store.save(url, best_strategy, True, len(data))
                return data, best_strategy

        # 🔥 Step 2: Try all strategies
        for strategy in self.strategies:
            data = self._run_strategy(strategy, extractor, soup, instruction)

            success = not self.detect_failure(data)

            self.selector_store.save(url, strategy, success, len(data))

            if success:
                return data, strategy

        return [], "failed"

    def _run_strategy(self, strategy, extractor, soup, instruction):
        if strategy == "pattern":
            return extractor.extract(str(soup), instruction)

        elif strategy == "text":
            return self._text_based_extraction(soup)

        elif strategy == "structure":
            return self._structure_based_extraction(soup)

        return []

    def _text_based_extraction(self, soup):
        results = []

        for tag in soup.find_all(string=True):
            text = tag.strip()
            if any(k in text.lower() for k in ["price", "₹", "$", "£"]):
                results.append(text)

        return list(set(results))

    def _structure_based_extraction(self, soup):
        results = []

        items = soup.find_all("article")

        for item in items:
            text = item.get_text(" ", strip=True)
            if len(text) > 20:
                results.append(text)

        return results[:20]