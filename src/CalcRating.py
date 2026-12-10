from Types import DataType, RatingType


class CalcRating:
    def __init__(self, data: DataType) -> None:
        self.data = data

    def calc(self) -> RatingType:
        return {
            name: sum(score for _, score in subjects) / (len(subjects) + 1)
            for name, subjects in self.data.items()
            if subjects
        }
