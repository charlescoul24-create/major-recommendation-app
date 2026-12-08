# main.py
# Role 4: Main Window and Integration - launches the app, reloads data, and handles file errors.

import os
import tkinter as tk
from tkinter import messagebox

# Ensure relative paths work even if main.py is launched from another directory.
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from assessment import load_assessment
from quiz_screen import open_quiz

# Default data files located inside the project's data folder.
CHOICES_FILE = "data/choices.txt"      # str
QUESTIONS_FILE = "data/question.txt"   # str

# Theme colors (Morgan State University Navy & Orange palette).
BG_COLOR = "#F3F6FA"
NAVY = "#1B365D"
ORANGE = "#E87722"
ORANGE_ACTIVE = "#CF6515"
CARD_BG = "#FFFFFF"
BORDER_COLOR = "#D8E1EB"
TEXT_DARK = "#0F172A"
TEXT_MUTED = "#475569"


# Centers a Tkinter window on the user's screen with the given width and height.
def center_window(window, width: int, height: int) -> None:
    screen_w = window.winfo_screenwidth()
    screen_h = window.winfo_screenheight()
    pos_x = max(0, (screen_w - width) // 2)
    pos_y = max(0, (screen_h - height) // 2)
    window.geometry(f"{width}x{height}+{pos_x}+{pos_y}")


# Updates the status pill colors and text on the main screen.
def set_status_badge(message: str, is_ready: bool) -> None:
    if is_ready:
        status_label.config(text=message, bg="#E8F5E9", fg="#1B5E20")
    else:
        status_label.config(text=message, bg="#FDECEA", fg="#B71C1C")


# Loads and validates both data files, returning an Assessment or None on error.
def load_data():
    if not os.path.exists(CHOICES_FILE):
        messagebox.showerror("Missing File", "Could not find data file: " + CHOICES_FILE)
        return None

    if not os.path.exists(QUESTIONS_FILE):
        messagebox.showerror("Missing File", "Could not find data file: " + QUESTIONS_FILE)
        return None

    try:
        assessment = load_assessment(CHOICES_FILE, QUESTIONS_FILE)
    except Exception:
        messagebox.showerror(
            "Load Error",
            "The data files couldn't be loaded. Ask an admin to check the format.",
        )
        return None

    if len(assessment.questions) == 0 or len(assessment.choices) == 0:
        messagebox.showerror(
            "Empty Data",
            "The data files have 0 questions or 0 choices. Ask an admin to check them.",
        )
        return None

    return assessment


# Reloads the data files fresh and opens the quiz window if valid.
def take_quiz_clicked() -> None:
    assessment = load_data()
    if assessment is None:
        set_status_badge("Data error: please check the data folder", False)
        return

    set_status_badge(
        "Ready: "
        + str(len(assessment.questions))
        + " questions, "
        + str(len(assessment.choices))
        + " choices",
        True,
    )
    open_quiz(root, assessment)


# Build the main window.
root = tk.Tk()
root.title("Recommendation Engine")
root.configure(bg=BG_COLOR)
root.minsize(540, 420)
center_window(root, 580, 440)

# Top Navy Header Banner
header_frame = tk.Frame(root, bg=NAVY)
header_frame.pack(fill="x")

tk.Label(
    header_frame,
    text="MORGAN STATE UNIVERSITY",
    font=("Segoe UI", 9, "bold"),
    bg=NAVY,
    fg="#F4A261",
).pack(pady=(18, 2))

tk.Label(
    header_frame,
    text="Recommendation Engine",
    font=("Segoe UI", 20, "bold"),
    bg=NAVY,
    fg="#FFFFFF",
).pack()

tk.Label(
    header_frame,
    text="Academic Major Assessment & Decision Matrix",
    font=("Segoe UI", 10),
    bg=NAVY,
    fg="#CBD5E1",
).pack(pady=(2, 18))

# Orange accent stripe under header
tk.Frame(root, bg=ORANGE, height=4).pack(fill="x")

# Main white card container
card_border = tk.Frame(root, bg=BORDER_COLOR, padx=1, pady=1)
card_border.pack(fill="both", expand=True, padx=32, pady=24)

card_frame = tk.Frame(card_border, bg=CARD_BG, padx=28, pady=24)
card_frame.pack(fill="both", expand=True)

status_label = tk.Label(
    card_frame,
    text="",
    font=("Segoe UI", 10, "bold"),
    padx=14,
    pady=6,
)
status_label.pack(pady=(0, 14))

tk.Label(
    card_frame,
    text=(
        "Rate each statement from 1 (Strongly Disagree) to 5 (Strongly Agree)\n"
        "to discover your top 3 best-matching academic majors."
    ),
    font=("Segoe UI", 10),
    bg=CARD_BG,
    fg=TEXT_MUTED,
    justify="center",
).pack(pady=(0, 20))

tk.Button(
    card_frame,
    text="Take Quiz",
    width=22,
    font=("Segoe UI", 11, "bold"),
    bg=ORANGE,
    fg="#FFFFFF",
    activebackground=ORANGE_ACTIVE,
    activeforeground="#FFFFFF",
    relief="flat",
    bd=0,
    pady=9,
    cursor="hand2",
    command=take_quiz_clicked,
).pack(pady=(0, 10))

tk.Button(
    card_frame,
    text="Quit",
    width=22,
    font=("Segoe UI", 10, "bold"),
    bg="#E2E8F0",
    fg=TEXT_DARK,
    activebackground="#CBD5E1",
    activeforeground=TEXT_DARK,
    relief="flat",
    bd=0,
    pady=7,
    cursor="hand2",
    command=root.destroy,
).pack()

# Check the data once at startup and show the status summary.
starting_data = load_data()
if starting_data is not None:
    set_status_badge(
        "Ready: "
        + str(len(starting_data.questions))
        + " questions, "
        + str(len(starting_data.choices))
        + " choices",
        True,
    )
else:
    set_status_badge("Data error: please check the data folder", False)

root.mainloop()
