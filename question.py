# question.py
# Role 1: Question class representing a single quiz prompt.


class Question:
    # Stores the prompt text for one quiz question.
    def __init__(self, text: str) -> None:
        self.text = text
