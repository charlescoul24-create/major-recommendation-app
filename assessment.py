# assessment.py
# Role 1: Composite Assessment class and data-loading builder function.

from choice import Choice
from choice_loader import load_choices
from question import Question
from score_loader import load_questions_and_scores


# Sort key helper returning the total score from a (total, choice) pair so ties never crash.
def get_total(pair: tuple) -> int:
    return pair[0]


class Assessment:
    # Stores the full list of Question objects and Choice objects for an assessment.
    def __init__(self, questions: list, choices: list) -> None:
        self.questions = questions
        self.choices = choices

    # Ranks all choices against the user's answers and returns the top 'count' (total, choice) pairs.
    def top_matches(self, answers: list, count: int = 3) -> list:
        ranked = []
        for choice in self.choices:
            ranked.append((choice.score(answers), choice))

        ranked.sort(key=get_total, reverse=True)
        return ranked[:count]


# Loads questions, choice descriptions, and scores from disk into a ready-to-use Assessment.
def load_assessment(choices_path: str, questions_path: str) -> Assessment:
    details = load_choices(choices_path)
    questions, scores = load_questions_and_scores(questions_path, choices_path)

    if details is None or questions is None or scores is None:
        raise ValueError("One or more data files could not be read.")

    if len(questions) == 0 or len(details) == 0:
        raise ValueError("Data files must contain at least one question and one choice.")

    if set(details.keys()) != set(scores.keys()):
        raise ValueError("Choice descriptions and choice score rows do not match.")

    question_list = []
    for question_text in questions:
        question_list.append(Question(question_text))

    choice_list = []
    for name, description in details.items():
        choice_scores = scores[name]
        if len(choice_scores) != len(question_list):
            raise ValueError(
                f"Choice '{name}' has {len(choice_scores)} scores, "
                f"expected {len(question_list)}."
            )
        choice_list.append(Choice(name, description, choice_scores))

    return Assessment(question_list, choice_list)
