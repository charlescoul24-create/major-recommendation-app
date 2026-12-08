# choice.py
# Role 1: Choice class representing one recommendable major and its scoring methods.


class Choice:
    # Stores the choice's name, description, and list of 1-5 scores per question.
    def __init__(self, name: str, description: str, scores: list) -> None:
        self.name = name
        self.description = description
        self.scores = scores

    # Multiplies each user answer by this choice's score for the same question and sums them.
    def score(self, answers: list) -> int:
        total = 0
        for index in range(len(answers)):
            total += answers[index] * self.scores[index]
        return total

    # Converts this choice's total score into a rounded match percentage (0-100).
    def match_percent(self, answers: list) -> int:
        if len(answers) == 0:
            return 0
        max_possible = 25 * len(answers)
        return round(self.score(answers) / max_possible * 100)
