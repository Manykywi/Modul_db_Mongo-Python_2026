class DecisionService:

    def __init__(self):
        # ваги критеріїв (сума = 1)
        self.weights = {
            "cost": 0.4,
            "speed": 0.2,
            "quality": 0.2,
            "weight": 0.2
        }

    def calculate_score(self, item):

        score = (
            (1 / item["cost"]) * self.weights["cost"] +
            item["speed"] * self.weights["speed"] +
            item["quality"] * self.weights["quality"] +
            item["weight"] * self.weights["weight"]
        )

        return score