# score_loader.py
# Loads the list of quiz questions and each choice's 1-5 score list.

import os


# Reads question strings from the questions file, stripping leading "(n)" numbers.
def _read_questions(questions_path: str) -> list:
    questions = []

    with open(questions_path, "r", encoding="utf-8") as file:
        for line_num, raw_line in enumerate(file, start=1):
            line = raw_line.strip()
            if not line:
                continue

            if not line.startswith("(") or ")" not in line:
                print(f"Warning: skipping question line {line_num}, bad format.")
                continue

            prefix, question_text = line.split(")", 1)
            number_text = prefix[1:].strip()
            question_text = question_text.strip()

            if not number_text.isdigit() or not question_text:
                print(f"Warning: skipping question line {line_num}, bad format.")
                continue

            questions.append(question_text)

    return questions


# Reads each choice's comma-separated 1-5 scores from the choices file.
def _read_scores(choices_path: str) -> dict:
    scores = {}
    current_choice = None

    with open(choices_path, "r", encoding="utf-8") as file:
        for line_num, raw_line in enumerate(file, start=1):
            line = raw_line.strip()
            if not line:
                continue

            # Header line such as "(1) Accounting: Prepares students..."
            if line.startswith("("):
                if ")" not in line:
                    print(f"Warning: skipping line {line_num}, missing ')'.")
                    current_choice = None
                    continue

                text = line.split(")", 1)[1].strip()
                if ":" not in text:
                    print(f"Warning: skipping line {line_num}, missing ':'.")
                    current_choice = None
                    continue

                choice_name = text.split(":", 1)[0].strip()
                if not choice_name:
                    print(f"Warning: skipping line {line_num}, missing choice name.")
                    current_choice = None
                    continue

                current_choice = choice_name
                scores[current_choice] = []
                continue

            # Score row belonging to the most recent choice header.
            if current_choice is None:
                print(f"Warning: skipping line {line_num}, scores have no matching choice header.")
                continue

            for raw_value in line.split(","):
                token = raw_value.strip()
                if not token:
                    continue

                try:
                    value = int(token)
                except ValueError:
                    print(f"Warning: non-numeric score '{token}' on line {line_num}; skipping.")
                    continue

                if value < 1 or value > 5:
                    print(f"Warning: score {value} outside 1-5 on line {line_num}; skipping.")
                    continue

                scores[current_choice].append(value)

    return scores


# Loads questions and choice scores, returning (questions, scores).
def load_questions_and_scores(questions_path: str, choices_path: str = None) -> tuple:
    if choices_path is None:
        folder = os.path.dirname(questions_path)
        choices_path = os.path.join(folder, "choices.txt") if folder else "choices.txt"

    try:
        questions = _read_questions(questions_path)
        scores = _read_scores(choices_path)
    except FileNotFoundError as err:
        print(f"Error: could not find file '{err.filename}'.")
        return None, None
    except UnicodeDecodeError:
        print("Error: data file is not valid UTF-8 text.")
        return None, None
    except OSError as err:
        print(f"Error: could not read data files: {err}")
        return None, None

    # Verify that every choice has one score for every loaded question.
    for choice_name, choice_scores in scores.items():
        if len(choice_scores) != len(questions):
            print(
                f"Warning: '{choice_name}' has {len(choice_scores)} scores, "
                f"expected {len(questions)}."
            )

    return questions, scores
