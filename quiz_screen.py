# quiz_screen.py
# Role 2: Quiz Screen - asks questions one at a time using plain Tkinter functions.

import tkinter as tk
from tkinter import messagebox
from results_screen import show_results

# Theme palette
BG_COLOR = "#F3F6FA"
NAVY = "#1B365D"
NAVY_ACTIVE = "#122642"
ORANGE = "#E87722"
CARD_BG = "#FFFFFF"
BORDER_COLOR = "#D8E1EB"
TEXT_DARK = "#0F172A"
TEXT_MUTED = "#475569"

RATING_LABELS = {
    1: "1\nStrongly\nDisagree",
    2: "2\nDisagree\n ",
    3: "3\nNeutral\n ",
    4: "4\nAgree\n ",
    5: "5\nStrongly\nAgree",
}

# Shared quiz state used by the screen functions.
current_assessment = None  # Assessment: the loaded quiz data
answers = []               # list of int: the user's answers so far
index = 0                  # int: which question we're on (0 = first)
quiz_window = None         # tk.Toplevel: the quiz window
counter_label = None       # tk.Label: shows "Question 1 of 25"
question_label = None      # tk.Label: shows the question text
selected = None            # tk.IntVar: the picked answer (0 = nothing picked)
progress_fill = None       # tk.Frame: visual progress bar fill


# Centers a Toplevel window on screen.
def _center_window(window, width: int, height: int) -> None:
    screen_w = window.winfo_screenwidth()
    screen_h = window.winfo_screenheight()
    pos_x = max(0, (screen_w - width) // 2)
    pos_y = max(0, (screen_h - height) // 2)
    window.geometry(f"{width}x{height}+{pos_x}+{pos_y}")


# Opens the quiz window, resets shared variables, and displays the first question.
def open_quiz(root: tk.Tk, assessment) -> None:
    global current_assessment, answers, index
    global quiz_window, counter_label, question_label, selected, progress_fill

    current_assessment = assessment
    answers = []
    index = 0

    quiz_window = tk.Toplevel(root)
    quiz_window.title("Quiz")
    quiz_window.configure(bg=BG_COLOR)
    quiz_window.minsize(640, 480)
    _center_window(quiz_window, 680, 510)

    # Top Navy header bar with title and "Question X of Y" badge
    header_bar = tk.Frame(quiz_window, bg=NAVY, padx=28, pady=16)
    header_bar.pack(fill="x")

    tk.Label(
        header_bar,
        text="Major Recommendation Quiz",
        font=("Segoe UI", 14, "bold"),
        bg=NAVY,
        fg="#FFFFFF",
    ).pack(side="left")

    counter_label = tk.Label(
        header_bar,
        text="",
        font=("Segoe UI", 10, "bold"),
        bg="#294B7A",
        fg="#FFFFFF",
        padx=12,
        pady=4,
    )
    counter_label.pack(side="right")

    # Smooth visual progress bar track + fill
    progress_track = tk.Frame(quiz_window, bg="#DCE4EE", height=6)
    progress_track.pack(fill="x")
    progress_fill = tk.Frame(progress_track, bg=ORANGE, height=6)
    progress_fill.place(relx=0, rely=0, relwidth=0.04, relheight=1.0)

    # Question statement card
    q_border = tk.Frame(quiz_window, bg=BORDER_COLOR, padx=1, pady=1)
    q_border.pack(fill="x", padx=28, pady=(22, 14))

    q_card = tk.Frame(q_border, bg=CARD_BG, padx=26, pady=22)
    q_card.pack(fill="both")

    tk.Label(
        q_card,
        text="STATEMENT TO RATE",
        font=("Segoe UI", 9, "bold"),
        bg=CARD_BG,
        fg=ORANGE,
    ).pack(anchor="w", pady=(0, 8))

    question_label = tk.Label(
        q_card,
        text="",
        font=("Segoe UI", 13),
        bg=CARD_BG,
        fg=TEXT_DARK,
        wraplength=560,
        justify="left",
        height=3,
        anchor="nw",
    )
    question_label.pack(fill="x")

    # Rating options card
    r_border = tk.Frame(quiz_window, bg=BORDER_COLOR, padx=1, pady=1)
    r_border.pack(fill="x", padx=28, pady=(0, 16))

    r_card = tk.Frame(r_border, bg=CARD_BG, padx=20, pady=16)
    r_card.pack(fill="both")

    tk.Label(
        r_card,
        text="1 = Strongly disagree          3 = Neutral          5 = Strongly agree",
        font=("Segoe UI", 9, "bold"),
        bg=CARD_BG,
        fg=TEXT_MUTED,
    ).pack(pady=(0, 12))

    # The five radio buttons share one IntVar so only one answer can be selected.
    selected = tk.IntVar(value=0)
    answer_row = tk.Frame(r_card, bg=CARD_BG)
    answer_row.pack()

    for number in range(1, 6):
        tk.Radiobutton(
            answer_row,
            text=RATING_LABELS[number],
            variable=selected,
            value=number,
            indicatoron=False,
            font=("Segoe UI", 10, "bold"),
            width=11,
            pady=8,
            bg="#F8FAFC",
            fg=NAVY,
            selectcolor="#FFE4CC",
            activebackground="#FFE4CC",
            activeforeground=NAVY,
            relief="solid",
            bd=1,
            cursor="hand2",
        ).pack(side="left", padx=5)

    # Bottom navigation button
    footer = tk.Frame(quiz_window, bg=BG_COLOR)
    footer.pack(fill="x", padx=28, pady=(0, 18))

    tk.Button(
        footer,
        text="Next",
        width=16,
        font=("Segoe UI", 11, "bold"),
        bg=NAVY,
        fg="#FFFFFF",
        activebackground=NAVY_ACTIVE,
        activeforeground="#FFFFFF",
        relief="flat",
        bd=0,
        pady=9,
        cursor="hand2",
        command=next_question,
    ).pack(side="right")

    show_question()


# Displays the current question text, updates the progress counter, and clears selection.
def show_question() -> None:
    total_questions = len(current_assessment.questions)
    counter_label.config(text="Question " + str(index + 1) + " of " + str(total_questions))
    question_label.config(text=current_assessment.questions[index].text)
    selected.set(0)

    if progress_fill is not None and total_questions > 0:
        progress_ratio = (index + 1) / total_questions
        progress_fill.place(relx=0, rely=0, relwidth=progress_ratio, relheight=1.0)


# Validates and saves the selected answer, advances to the next question, or shows results.
def next_question() -> None:
    global index

    answer = selected.get()
    if answer == 0:
        messagebox.showerror("No answer", "Pick an answer first.")
        return

    answers.append(answer)
    index += 1

    if index < len(current_assessment.questions):
        show_question()
    else:
        show_results(quiz_window, current_assessment, answers)
