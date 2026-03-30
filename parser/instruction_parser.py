import re


class InstructionParser:
    def __init__(self):
        # Define keyword mappings
        self.target_keywords = {
            "price": ["price", "cost", "amount"],
            "title": ["title", "name", "product name"],
            "rating": ["rating", "stars", "review"],
            "link": ["link", "url"],
        }

    def parse(self, instruction: str) -> dict:
        instruction = instruction.lower()

        result = {
            "action": None,
            "target": None,
            "pattern": None,
            "raw": instruction
        }

        # Detect action
        if "extract" in instruction or "get" in instruction:
            result["action"] = "extract"

        # Detect target
        for key, keywords in self.target_keywords.items():
            if any(word in instruction for word in keywords):
                result["target"] = key
                break

        # Detect pattern
        if result["target"] == "price":
            result["pattern"] = "currency"
        elif result["target"] == "rating":
            result["pattern"] = "rating"
        else:
            result["pattern"] = "text"

        return result