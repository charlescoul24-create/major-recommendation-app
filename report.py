# report.py
# Bonus Feature: Builds and saves a timestamped text report of a user's quiz results.

import os
from datetime import datetime


# Builds the full plain-text summary with user name, all Q&A ratings, and top 3 matches.
def build_report(user_name: str, assessment, answers: list) -> str:
    clean_name = user_name.strip() if user_name.strip() else "Student"
    lines = []

    lines.append("============================================================")
    lines.append("        MORGAN STATE UNIVERSITY - MAJOR RECOMMENDATION")
    lines.append("============================================================")
    lines.append("Student Name: " + clean_name)
    lines.append("Generated:    " + datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    lines.append("")

    lines.append("TOP 3 RECOMMENDED MAJORS")
    lines.append("------------------------------------------------------------")
    top_three = assessment.top_matches(answers)
    for rank, (total, choice) in enumerate(top_three, start=1):
        percent = choice.match_percent(answers)
        badge = "  [YOUR TOP MATCH!]" if rank == 1 else ""
        lines.append(
            f"{rank}. {choice.name}: {total} points ({percent}% match){badge}"
        )
        lines.append(f"   {choice.description}")
        lines.append("")

    lines.append("YOUR QUESTION RESPONSES (1 = Strongly Disagree, 5 = Strongly Agree)")
    lines.append("------------------------------------------------------------")
    for idx, question in enumerate(assessment.questions):
        user_rating = answers[idx] if idx < len(answers) else "N/A"
        lines.append(f"Q{idx + 1}. {question.text}")
        lines.append(f"    Your Rating: {user_rating} / 5")

    lines.append("============================================================")
    return "\n".join(lines) + "\n"


# Saves report_text inside 'folder' with a timestamped filename that never overwrites old reports.
def save_report(report_text: str, user_name: str, folder: str = "reports") -> str:
    os.makedirs(folder, exist_ok=True)

    # Keep only safe filename characters from the user's name.
    raw_name = user_name.strip() if user_name.strip() else "Student"
    safe_chars = []
    for ch in raw_name:
        if ch.isalnum() or ch in ("_", "-"):
            safe_chars.append(ch)
        elif ch == " ":
            safe_chars.append("_")
    safe_name = "".join(safe_chars).strip("_") or "Student"

    timestamp = datetime.now().strftime("%Y-%m-%d_%H%M%S")
    base_filename = f"{safe_name}_{timestamp}"
    file_path = os.path.join(folder, base_filename + ".txt")

    # Guarantee an existing report is never overwritten even if clicked twice in one second.
    counter = 1
    while os.path.exists(file_path):
        file_path = os.path.join(folder, f"{base_filename}_{counter}.txt")
        counter += 1

    with open(file_path, "w", encoding="utf-8") as report_file:
        report_file.write(report_text)

    return file_path
