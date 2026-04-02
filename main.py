import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from data.mongo_repository import MongoRepository
from service.scoring_service import ScoringService
from service.decision_service import DecisionService

repo = MongoRepository()
scoring = ScoringService()
decision = DecisionService()

data = repo.get_all()

mode = "score"

if mode == "raw":
    print("Сирі дані:")
    for item in data:
        print(item)

elif mode == "normalized":
    print("Нормалізовані:")
    for item in data:
        print(scoring.normalize(item))

elif mode == "score":
    print("Рейтинг альтернатив:")

    results = []

    for item in data:
        normalized = scoring.normalize(item)
        score = decision.calculate_score(normalized)

        results.append({
            "name": normalized["name"],
            "score": score
        })

    # сортування
    results.sort(key=lambda x: x["score"], reverse=True)


    for r in results:
        print(r)

    best = results[0]

    print("Найкраща альтернатива:", best["name"])
    print("Пояснення:")
    print("Вибір зроблено на основі зваженої суми критеріїв:")
    print("cost(min)=0.4, speed=0.2, quality=0.2, weight=0.2")
    print("Максимальний інтегральний бал:", best["score"])

