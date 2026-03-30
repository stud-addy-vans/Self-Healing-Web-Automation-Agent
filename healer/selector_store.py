class SelectorStore:
    def __init__(self):
        self.store = {}

    def save(self, url, strategy, success, data_count):
        if url not in self.store:
            self.store[url] = {}

        if strategy not in self.store[url]:
            self.store[url][strategy] = {
                "success_count": 0,
                "fail_count": 0,
                "total_data": 0
            }

        if success:
            self.store[url][strategy]["success_count"] += 1
            self.store[url][strategy]["total_data"] += data_count
        else:
            self.store[url][strategy]["fail_count"] += 1

    def get_best_strategy(self, url):
        strategies = self.store.get(url, {})

        best = None
        best_score = -1

        for strategy, stats in strategies.items():
            success = stats["success_count"]
            fail = stats["fail_count"]
            total = success + fail

            if total == 0:
                continue

            success_rate = success / total
            avg_data = stats["total_data"] / max(success, 1)

            score = (success_rate * 0.7) + (avg_data * 0.3)

            if score > best_score:
                best_score = score
                best = strategy

        return best