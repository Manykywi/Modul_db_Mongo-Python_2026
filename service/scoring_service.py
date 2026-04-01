class ScoringService:

    speed_map = {
        "low": 1,
        "middle": 2,
        "high": 3
    }

    quality_map = {
        "low": 1,
        "middle": 2,
        "high": 3
    }

    weight_map = {
        "heavy": 1,
        "normal": 2,
        "light": 3,
        "very-light": 4
    }

    def normalize(self, item):
        return {
            "name": item["name"],
            "cost": item["cost"],
            "speed": self.speed_map[item["speed"]],
            "quality": self.quality_map[item["quality"]],
            "weight": self.weight_map[item["weight"]]
        }