from statistics import quantiles

from Types import RatingType


class CalcFirstQuartile:
    def __init__(self, rating: RatingType) -> None:
        self.rating = rating

    def threshold(self) -> float | None:
        scores = list(self.rating.values())
        if not scores:
            return None
        if len(scores) == 1:
            return scores[0]
        return quantiles(scores, n=4, method="inclusive")[0]

    def calc(self) -> RatingType:
        limit = self.threshold()
        if limit is None:
            return {}

        ordered = sorted(
            self.rating.items(), key=lambda student: (student[1], student[0])
        )
        return {name: score for name, score in ordered if score <= limit}
