
class Allergies:
    ALLERGENS = [
        "eggs",
        "peanuts",
        "shellfish",
        "strawberries",
        "tomatoes",
        "chocolate",
        "pollen",
        "cats"
    ]

    def __init__(self, score):
        self.score = score

    def allergic_to(self, item):
        if item not in self.ALLERGENS:
            return False

        value = 1 << self.ALLERGENS.index(item)

        return bool(self.score & value)

    @property
    def lst(self):
        return [
            item for item in self.ALLERGENS
            if self.allergic_to(item)
        ]
