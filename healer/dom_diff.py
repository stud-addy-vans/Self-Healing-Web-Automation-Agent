from bs4 import BeautifulSoup


class DOMDiff:
    def __init__(self):
        self.previous_structures = {}

    def extract_structure(self, html: str):
        """
        Extract simplified DOM structure
        """
        soup = BeautifulSoup(html, "lxml")

        structure = []

        for tag in soup.find_all(True):
            structure.append(tag.name)

        return structure

    def compare(self, url: str, new_html: str):
        """
        Compare old vs new DOM structure
        """
        new_structure = self.extract_structure(new_html)

        if url not in self.previous_structures:
            self.previous_structures[url] = new_structure
            return {
                "status": "first_visit",
                "change_ratio": 0
            }

        old_structure = self.previous_structures[url]

        diff = self._calculate_difference(old_structure, new_structure)

        # Update stored structure
        self.previous_structures[url] = new_structure

        return {
            "status": "compared",
            "change_ratio": diff
        }

    def _calculate_difference(self, old, new):
        """
        Simple difference metric
        """
        old_set = set(old)
        new_set = set(new)

        added = new_set - old_set
        removed = old_set - new_set

        total = len(old_set.union(new_set))

        if total == 0:
            return 0

        change_ratio = (len(added) + len(removed)) / total

        return round(change_ratio, 3)